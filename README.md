# Build Pulse

CI/CD Process real-time monitoring framework including CI/CD pipelines metrics and logs extraction tool.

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

### Start Application

```console
./scripts/start.sh
```

Historical data collection is run at application startup and might take a while to complete.

### Listening to Job events

Configure GitLab job events webhook to send data to the `/api/v1/job/ingest` endpoint.

For localhost use Hookdeck to generate url match for localhost webhook and start listening.

```console
./scripts/post-start.sh
```

## Process Metrics

 **Metric**               | **Description**
--------------------------|-------------------------------------------------------------------------
 **Pipeline Duration**            | The mean time it takes for CI/CD pipelines to run
 **Deployment Frequency** | The frequency at which the deployment jobs are successfully executed
 **Failure Rate**         | The percentage of pipeline jobs that failed
 **Brown Failure Rate**         | The percentage of failed  jobs that changed to success after retries [[ref](https://mcis.cs.queensu.ca/publications/2022/icse22.pdf)]
 **Brown Failure Duration**         | The total machine time of failed jobs that changed to success after retries
 **Brown Failure Repair Delay**         | The total elapsed time between retries of brown failures.
 **Mean Time To Repair** | The mean time that elapsed between failed jobs and their successful retries

## Support

To require support, please contact <ahenrij@gmail.com>

## Roadmap

* [x] Configure database

* [x] Implement data models

* [x] Integrate historical data using glbuild

* [x] Listen to and Integrate real-time data via webhook

* [ ] Schedule historical data collection for external projects

* [ ] Add API metrics routes

## License

This project is licensed under the terms of the MIT license.
