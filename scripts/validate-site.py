#!/usr/bin/env python3
"""Smoke-check generated pages, navigation, metadata and the web résumé."""
from pathlib import Path
import sys
from urllib.parse import urlsplit

from lxml import html

root = Path(sys.argv[1] if len(sys.argv) > 1 else "public")
pages = ["", "about", "resume", "projects", "projects/companion", "more",
         "blogs", "advent-of-code", "bucketlist"]
documents = {}
for path in pages:
    filename = root / path / "index.html"
    assert filename.is_file(), f"Missing page: {filename}"
    documents[path] = html.fromstring(filename.read_text())
    for href in documents[path].xpath("//a/@href | //img/@src | //link[@rel='stylesheet']/@href"):
        url = urlsplit(href)
        if not url.path or (url.netloc and url.netloc != "jeffreyxiao.com"):
            continue
        if not url.path.startswith("/"):
            continue
        target = root / url.path.lstrip("/")
        assert target.is_file() or (target / "index.html").is_file(), (path, href)

home = documents[""]
nav = home.xpath("//nav[contains(@class, 'menu')]//a/@href")
assert nav == ["/about/", "/projects/", "/blogs/", "/resume/", "/more/"], nav
assert home.xpath("//link[@rel='canonical']/@href") == ["https://jeffreyxiao.com/"]
assert home.xpath("//meta[@property='og:image']/@content") == [
    "https://jeffreyxiao.com/images/headshot.jpeg"]
headings = documents["resume"].xpath("//main[contains(@class,'resume')]//h2/text()")
assert headings == ["Work Experience", "Personal Projects", "Education", "Technical skills"]
resume = documents["resume"]
companies = resume.xpath("//article[@class='resume-company']")
assert len(companies) == 6
assert "Scale AI" in companies[0].xpath("./h3")[0].text_content()
assert "MongoDB" in companies[1].xpath("./h3")[0].text_content()
assert companies[0].xpath(".//li[@class='resume-role']//ul") == []
assert companies[1].xpath(".//li[@class='resume-role']/h4/text()") == [
    "Software Engineer III", "Software Engineer II",
    "Software Engineering Intern", "Software Engineering Intern"]
assert len(resume.xpath("//li[@class='resume-role']")) == 10
text = resume.text_content()
for phrase in ("Scale AI", "MongoDB", "Companion", "University of Pennsylvania", "Technical skills"):
    assert phrase in text, phrase
assert "High School Diploma" not in text
assert not list((root / "resume").rglob("*.pdf"))
assert not resume.xpath("//a[contains(@href, '.pdf')]")
assert "ultramarathon" not in documents["about"].text_content().lower()
assert "ultrarunner" not in documents["about"].text_content().lower()
print("Site smoke checks passed: routes, local links, nav, metadata and web résumé")
