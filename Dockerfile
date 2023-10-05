# ======================================== #
#               Base Image                 #
# ======================================== #
FROM python:3.10.5-slim-buster as base

# Install missing packages and poetry
RUN apt-get update \ 
    && apt-get install -y --no-install-recommends curl \
    && curl -sSL https://install.python-poetry.org | python3 - \
    && apt-get remove --purge -y curl \
    && apt-get autoremove -y \
    && rm -rf /var/lib/apt/lists/*

# Copy package config files and deps installation script
COPY ./pyproject.toml ./poetry.lock ./scripts/poetry-install.sh ./

ENV PATH="/root/.local/bin:$PATH"

# Install dependencies
RUN poetry config virtualenvs.create false \
  && chmod +x ./poetry-install.sh \
  && ./poetry-install.sh \
  && poetry run pip cache purge

# Copy application files
COPY . .

RUN chmod +x scripts/start.sh

# Start the API
CMD ["scripts/start.sh"]


# ======================================== #
#              Testing Image               #
# ======================================== #
FROM base AS test

# Install dev dependencies
RUN ./poetry-install.sh -d \
  && poetry run pip cache purge
