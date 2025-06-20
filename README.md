# Build Pulse

Python application for historical and real-time build (CI/CD pipeline) data integration.

* build-pulse
* cbdt-datastore
* cbdt-message-queue

## Installation

### Requirements

* [Python](https://www.python.org/downloads/) >= 3.10
* [Poetry](https://python-poetry.org/)
* [Docker](https://docs.docker.com/engine/install/)
* [Docker Compose](https://docs.docker.com/compose/install/)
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

(Optional) Update revision after any change to database model files

```script
alembic revision --autogenerate -m "revision message"
```

Fill in required Env. variables in `.env` and `docker-compose.yaml` files.

```bash
cp .env.example .env
```

### Start Application

Start the `datastore` and `message-broker` services.

```console
docker compose up -d
```

* PostgreSQL database can be accessed at [http://localhost:5432](http://localhost:5432) using [pgAdmin](https://www.pgadmin.org/)
* RabbitMQ management dashboard is available at [http://localhost:15672](http://localhost:15672)

(Optional) Restore data dump if available.

```bash
cat /path/to/glbuilds-*.sql | ./scripts/data/restore.sh
```

#### Development mode

Start `build-pulse` application in development mode.

```console
./scripts/start.sh
```

Please note that historical data collection with refresh is performed at application startup and may take some time to complete.

#### Docker

Build `build-pulse` Docker image.

```console
docker build -t buildpulse:latest .
```

Run `build-pulse` Docker image.

```console
docker run --env-file .env buildpulse
```

### Listening to Job Events

[Configure GitLab job events webhook](https://docs.gitlab.com/ee/user/project/integrations/webhooks.html#configure-webhooks) to send data to the `/api/v1/job/integrate` endpoint.

For __localhost testing__ use [Hookdeck](https://hookdeck.com/cli#docker) to generate url match for localhost webhook and start listening.

```console
./scripts/post-start.sh
```

## Run e2e tests

With the Broker started on port 5432, open your Docker terminal or your system's command prompt and run:

```console
docker exec -it buildpulse bash
```

Navigate to the `tests` folder:

```console
cd tests
```

And finally, you can run the test with:

```console
pytest
```

> You can add the `-s` flag to display more informations in the output:
>
> ```bash
> pytest -s
> ```

## Create Tests :

1. Create or update a test file in the folder `tests`
2. Add a test data file (if needed) in the `tests/data/` directory
3. Create a fixture in `conftest.py` to load and provide your test data(if needed)
   Example :

   ```python
   @pytest.fixture
   def fake_ai_models(shared_datadir):
   return json.loads((shared_datadir / "ai_models.json").read_text())
   ```

**(Optional)** Update or add helper functions in the `tests/mocks/` folder :

If your test requires mocking a specific SQLAlchemy call that isn’t yet handled, you may need to add or extend a mock setup in `tests/mocks/`

## Support

To require support, please contact Henri Aïdasso (<henri.aidasso.1@ens.etsmtl.ca> | <ahenrij@gmail.com>)

## Roadmap

* [X] Configure database
* [X] Implement data models
* [X] Integrate build data using __glbuild__
* [X] Listen to and Integrate real-time data via webhook
* [X] Schedule data collection for external projects
* [X] Broadcast new data availability in broker
* [X] Add API data search routes
* [ ] Improve unit tests coverage

## Supported CI Systems

* [X] GitLab CI/CD
* [ ] GitHub Actions

## License

This project is licensed under the terms of the MIT license.
