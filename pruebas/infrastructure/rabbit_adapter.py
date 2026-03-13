import pika
from domain.ports import EventPublisher

class RabbitMQPublisher(EventPublisher):
    def publish(self, message: str) -> bool:
        try:
            conn = pika.BlockingConnection(pika.ConnectionParameters(host='127.0.0.1'))
            chan = conn.channel()
            chan.queue_declare(queue="USUARIOS")
            chan.basic_publish(exchange="", routing_key="USUARIOS", body=message)
            conn.close()
            return True
        except Exception as e:
            print(f"Error RabbitMQ: {e}")
            return False