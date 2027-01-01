+++
title = "Companion"
description = "A private, personal AI assistant exploring persistent context, web chat, messaging, and controlled tool execution."
weight = 10
+++

Companion is my ongoing personal engineering project, motivated by a simple question: what would it take to build an assistant that fits into my daily life rather than requiring me to start over in every app?

The goal is one assistant with consistent context across the interfaces I already use, from a web app to messaging. I want it to help with everyday tasks while keeping personal data and external actions under the user's control.

## What I've built

- A responsive, authenticated web chat with persisted conversation history, streaming replies, and adapters for language model providers.
- A private iMessage integration trial for direct conversations. I've received an AI-generated reply on my phone; longer-term reliability and seamless cross-device continuity are still being validated.
- An opt-in shared web and messaging timeline, with explicit controls over what context can cross channels. The implementation has synthetic integration coverage; full device acceptance remains a work in progress.
- Reviewed reminder scheduling, a server-based time and time-zone tool, and a private memory interface for saving, searching, and correcting facts.
- A web app with installable PWA support, passkey enrollment, and a worker-backed task and reminder system.

## Architecture and engineering challenges

Companion uses TypeScript, Next.js, PostgreSQL, and independently running web and worker processes. The system separates incoming conversation requests from model execution, persistent state, and delivery. Model adapters and bounded tool interfaces let the software handle deterministic operations without relying on a model to guess.

Some of the most interesting work has been around reliability and permissions: preserving conversation history, keeping requests bounded, separating sensitive data from ordinary model context, making side effects reviewable, and distinguishing accepted messages from confirmed delivery. I use synthetic fixtures and integration tests to exercise failure paths without relying on live personal accounts.

## What's next

I'm working toward a more unified agent runtime, richer authorized tools, selective memory retrieval, and a smoother experience across web, installed PWA, and messaging interfaces. Background research, proactive assistance, and broader external actions are goals rather than capabilities I'm claiming are production-ready today.

Companion is a private, evolving project. This is a snapshot of the work as of January 2027, not a public service or a claim of complete cross-channel parity.
