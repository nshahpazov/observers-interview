# Observers Interview

An in-memory Observer / Pub-Sub kata designed as a git-history exercise.

## Overview

This repository evolves through four tagged steps:

- `step-1`: Basic publish/subscribe
- `step-2`: Multiple subscribers and `Subscription` instance
- `step-3`: Wildcard subscriptions
- `step-4`: Handler isolation and `PublishResult`

> Warning: checking out `step-1`..`step-4` may discard local tracked changes.

## Setup

Create a virtual environment and install dependencies:

```bash
make install
```

`make install` creates `.venv` and installs the package with test dependencies into it.
You can still activate the environment manually with `source .venv/bin/activate` if you prefer.

## Running tests

```bash
make test
```

## Switching steps

```bash
make step-1
make step-2
make step-3
make step-4
```

## Available steps

```bash
make steps
```
