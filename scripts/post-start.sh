#! /usr/bin/env bash

# Prompt for login or show currently login user
hookdeck whoami

# Configure hookdeck link
hookdeck listen 8000 gitlab-ci
