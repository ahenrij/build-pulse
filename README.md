# Build Pulse

CI/CD Pipelines (builds) historical and real-time data integration component.

## Supported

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

Install pre-commit hooks

```script
pre-commit install
```

Run tests

```script
poetry run pytest tests
```

Update revision after any change to database model files

```script
alembic revision --autogenerate -m "revision message"
```

### Start Application

```console
./scripts/start.sh
```

Please note that historical data collection with refresh is performed at application startup and may take some time to complete.

### Listening to Job events

Configure GitLab job events webhook to send data to the `/api/v1/job/integrate` endpoint.

For localhost use Hookdeck to generate url match for localhost webhook and start listening.

```console
./scripts/post-start.sh
```

## Support

To require support, please contact <ahenrij@gmail.com>

## Roadmap

* [x] Configure database

* [x] Implement data models

* [x] Integrate build data using _glbuild_

* [x] Listen to and Integrate real-time data via webhook

* [x] Schedule data collection for external projects

* [x] Broadcast new data availability in broker

* [x] Add API data search routes

## License

This project is licensed under the terms of the MIT license.
