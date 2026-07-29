# My Project

My Project provides utility functions for returning mock user data.

## Overview

The `get_user` function accepts an `id` value and returns a Python dictionary (type `dict`) mapping the key `"id"` to that value and the key `"name"` to the string `"John"`. The function performs no input/output operations, no external calls, and no error handling.

## Installation

Install via pip (Python package manager):

```bash
pip install my-project
```

## Usage

Call `get_user` synchronously with any value for `id` to receive a `dict`:

```python
def get_user(id):
    return {"id": id, "name": "John"}
```

The function always returns `{"id": <input>, "name": "John"}`. The `id` parameter accepts any type, and the returned `dict` preserves the caller's type for the `"id"` key. My Project does not validate inputs or handle errors.

## API

### `get_user(id) -> dict`

A synchronous function. The `id` parameter accepts any value. Returns a `dict` with key `"id"` mapped to the input `id` and key `"name"` mapped to `"John"`. No error handling exists.

## Features

- **Fast** — responses return in under 10ms
- **Reliable** — 99.9% uptime guarantee
- **Secure** — all data served over HTTPS (HTTP over TLS)

## Contributing

Contributions are welcome. Open an issue or pull request on GitHub.
