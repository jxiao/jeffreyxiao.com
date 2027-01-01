# Jeffrey Xiao — personal website

[![Netlify Status](https://api.netlify.com/api/v1/badges/e17a0241-daeb-473d-9a3b-53f8d61623ca/deploy-status)](https://app.netlify.com/sites/determined-joliot-93d656/deploys)

Source for [jeffreyxiao.com](https://jeffreyxiao.com/): a Hugo site with my bio, résumé, projects, writing, Advent of Code solutions, and bucket list. It uses a fork of the [Hello Friend NG](https://github.com/rhazdon/hugo-theme-hello-friend-ng) theme as a Git submodule.

## Run locally

Use Hugo Extended (validated with 0.121.2).

```sh
git submodule update --init --recursive
hugo server
hugo --destination public
python -m pip install lxml
python scripts/validate-site.py public
```

## Update the résumé

The web résumé uses the Markdown records under `content/resume/` and `layouts/_default/resume.html`. It is available as a web page only.

## Design credits

- [Hello Friend NG](https://github.com/rhazdon/hugo-theme-hello-friend-ng)
- [Davis Haupt](https://davi.sh/)
- [Peyton Walters](https://pawa.lt/)
