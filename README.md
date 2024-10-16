# Build Pulse

CI/CD Pipelines real-time data integration and monitoring framework.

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

## Display Metrics

### Retrieve data from projects

If you've never run the project yet. You should run the project first in order to retrieve data.
To do so, you need to set up your .env file (see the *.env.example* file for more information) and start the project (See more in *Installation* section)

### Copy data into PostgreSQL

Grafana doesn't accept data from MongoDB (at least on the free version). In consequence, a minimalist tool has been written in order to copy/paste the data from MongoDB directly into a PostgreSQL database.
*N.B: note that the data are stored directly in a JSONB format on PostgreSQL. There is no conversion to relational data*

To start the synchronization script, you can run this command, on the poetry environment (`poetry shell`):

```bash
python mongo_to_postgres/app.py
```

You will see a progress bar, you can just wait until finish.

### Open Grafana and set up your dashboard

Now, you can use the Grafana instance directly on this address: [localhost:3000](http://localhost:3000).

First of all, you have to add the PostgreSQL database as a data source for your Grafana. To do that, you have to go to the connections section of the setting (click [here](http://localhost:3000/connections/add-new-connection)), search for PostgreSQL and click on *Add new data source*.

Then, fill out the forms. Use the following information:

**Field** | **Value**
-|-
**Name**|grafana-postgresql-datasource (you can change it but if you do, you will need to modify the *data_source* variable value on the dahboard)
**Host URL**|[postgresql_container_name]:[port_number] (which is probably **postgres:5432**)
**Database_name**|the database name you enter on your .env file (postgres by default)
**Username**|The postgres username specified in the .env
**Password**|The postgres password specified in the .env
**TLS/SSL Mode**|Disable
**Version**|16

Now, you can use the already created dashboard, **Jobs metrics**, by importing it from from the folder *grafana/version* on this repository. (You have a + button where you can select *Import dashboard* in the top righ-hand corner). You can select to newest version of the associated JSON file.

You can also create another dashboard if you want.

### Use the *Jobs metrics* Grafana dashboard

The dashboard have multiple rows, one for a global view and where you will have a calculation made for all projects (with average or sum depending of the metric).
Other rows are automatically repeated for each project id and can be useful to see the diferences between two projects for example.

You also have variables on the dasboard, the first one, hidden (you can modify it on the dashboard settings) is the **data source**. This variable is usefull because all panels refer to it, so you can modify your data source quickly.
You also have two variables which are visible on top of the dashboard. The first one is named **Projects** and is the projects list. By default, the *All* setting is applied but you can easily filter projects thanks to it. The last variable is **Interval** belongs to the interval taken for metric calculation. By default, the setting is set to *day* but you can adjust it.
In addition to that, you can use the date range picker on the top righ-hand corner in order to adjust the interval where the data is picked and displayed.

### Save dashboards updates

The Grafana instance is persistent only in the context of the container and the associated mounted storage. Due to that, modification you will do on Grafana will stay if you stop and restard you containers but not if you delete your containers and, in addition, not outside of your laptop.

That's the reason why, if you want to save your modifications, you will have to export your dashboard by clicking on the share icon, select *Export*, leave the *Export for sharing externally* option off and click on **Save to file**.
Then, don't forget to put your new file on the *grafana/version* folder in addition to the old ones.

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
