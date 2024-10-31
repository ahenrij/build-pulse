"""Message Broker Publisher."""

import pika
import logging

from app.core.config import settings


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class Publisher:
    """Publisher Class."""

    def __init__(self, exchange: str):
        """Publisher constructor."""
        self.exchange = exchange
        self.EXCHANGE_TYPE = "topic"

    def broadcast(self, routing_key: str, message: str):
        """Broadcast message to routing key."""
        connection = self.create_connection()
        # Create channel and exchange
        channel = connection.channel()

        channel.exchange_declare(
            exchange=self.exchange, exchange_type=self.EXCHANGE_TYPE
        )
        # Publishes message to the exchange with the given routing key
        channel.basic_publish(
            exchange=self.exchange, routing_key=routing_key, body=message
        )
        logger.info("[x] Sent new data notification for %s", routing_key)

    def create_connection(self):
        """Returns connection to Message Queue."""
        credentials = pika.PlainCredentials(
            username=settings.RABBITMQ_DEFAULT_USER,
            password=settings.RABBITMQ_DEFAULT_PASS,
        )
        params = pika.ConnectionParameters(
            host=settings.MESSAGE_QUEUE_HOST,
            port=settings.MESSAGE_QUEUE_PORT,
            credentials=credentials,
        )
        return pika.BlockingConnection(params)


publisher = Publisher(
    exchange=settings.PROJECT_NAME,
)
