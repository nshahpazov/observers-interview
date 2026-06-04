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

Run:

```bash
make install
```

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
