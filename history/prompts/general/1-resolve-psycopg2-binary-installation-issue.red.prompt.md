---
id: 1
title: "Resolve psycopg2-binary Installation Issue"
stage: "red"
date_iso: "2026-01-17"
surface: "agent"
model: "claude-sonnet-4-5-20250929"
feature: "none"
branch: "1-backend"
user: "user"
command: "resolve psycopg2-binary installation error"
labels: ["database", "installation", "dependencies"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml:
  - "backend/requirements.txt"
tests_yaml: []
---

# Resolve psycopg2-binary Installation Issue

## Problem
The user encountered an error when trying to install `psycopg2-binary` due to missing `pg_config` executable. The error occurred because pip was attempting to build the package from source instead of using the pre-compiled binary wheel.

## Solution
1. Updated the psycopg2-binary version in requirements.txt from 2.9.9 to 2.9.11
2. Used the `--only-binary=psycopg2-binary` flag during installation to force pip to use pre-compiled wheels
3. Verified the installation worked correctly

## Changes Made
- Modified `backend/requirements.txt` to use psycopg2-binary==2.9.11
- Successfully installed all backend requirements with `pip install --only-binary=psycopg2-binary -r requirements.txt`

## Verification
Created and ran a test script to verify that psycopg2-binary imports correctly and functions as expected.

## Prompt Text
```
Installing build dependencies ... done
Getting requirements to build wheel ... error
error: subprocess-exited-with-error

× Getting requirements to build wheel did not run successfully.
│ exit code: 1
╰─> [34 lines of output]
    C:\Users\786\AppData\Local\Temp\pip-build-env-sktaq08j\overlay\Lib\site-packages\setuptools\dist.py:759: SetuptoolsDeprecationWarning: License classifiers are deprecated.
    !!

            ********************************************************************************
            Please consider removing the following classifiers in favor
    of a SPDX license expression:

            License :: OSI Approved :: GNU Library or Lesser General Public License (LGPL)

            See https://packaging.python.org/en/latest/guides/writing-pyproject-tol/#license for details.
            ********************************************************************************

    !!
        self._finalize_license_expression()
      running egg_info
      writing psycopg2_binary.egg-info\PKG-INFO
      writing dependency_links to psycopg2_binary.egg-info\dependency_links.txt
      writing top-level names to psycopg2_binary.egg-info\top_level.txt

      Error: pg_config executable not found.

      pg_config is required to build psycopg2 from source.  Please add the directory
      containing pg_config to the $PATH or specify the full executable path with the
      option:

          python setup.py build_ext --pg-config /path/to/pg_config build ...

      or with the pg_config option in 'setup.cfg'.

      If you prefer to avoid building psycopg2 from source, please install the PyPI
      'psycopg2-binary' package instead.

      For further information please check the 'doc/src/install.rst' file
(also at
      <https://www.psycopg.org/docs/install.html>).

      [end of output]

  note: This error originates from a subprocess, and is likely not a problem with pip.
ERROR: Failed to build 'psycopg2-binary' when getting requirements to bu resolve
```

## Response Summary
Resolved the psycopg2-binary installation issue by updating the version in requirements.txt and using the --only-binary flag to ensure pip uses pre-compiled wheels instead of trying to build from source.