# Pipeline Data Extraction

CI/CD pipelines metrics and logs extraction tool.

## Supported CI/CD Tools

* GitLab CI/CD

## Installation

### Requirements

* Python >= 3.10
* [Poetry](https://python-poetry.org/)
* Docker
* Docker Compose
* [Hookdeck](https://hookdeck.com/cli#docker)

### Resources

* [Test and Replay GitLab Webhooks on localhost with Hookdeck](https://hookdeck.com/webhooks/platforms/how-to-test-and-replay-gitlab-webhooks-on-localhost-with-hookdeck#create-a-gitlab-webhook)
* [GitLab - Create a personal access token (PAT)](https://docs.gitlab.com/ee/user/profile/personal_access_tokens.html)

In the root directory of the project, follow the next steps

## Getting started

Install dependencies

```script
poetry install
```

Create (or activate) virtual environment

```script
poetry shell
```

Install pre-commit hooks (linting)

```script
pre-commit install
```

### Start API

```console
./scripts/start.sh
```

### Configure Pipeline Events Webhook

Use Hookdeck to generate url match for localhost webhook

```console
./scripts/post-start.sh
```

## Support

To require support, please contact <ahenrij@gmail.com>

## Roadmap

- [x] Configure database

- [x] Implement data models

- [x] Integrate historical data using glbuild

- [x] Listen to and Integrate real-time data via webhook

- [ ] Schedule historical data collection for external projects

- [ ] Add API metrics routes

## Contributing

State if you are open to contributions and what your requirements are for accepting them.

For people who want to make changes to your project, it's helpful to have some documentation on how to get started. Perhaps there is a script that they should run or some environment variables that they need to set. Make these steps explicit. These instructions could also be useful to your future self.

You can also document commands to lint the code or run tests. These steps help to ensure high code quality and reduce the likelihood that the changes inadvertently break something. Having instructions for running tests is especially helpful if it requires external setup, such as starting a Selenium server for testing in a browser.

## License

This project is licensed under the terms of the MIT license.
