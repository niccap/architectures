# RabbitMQ - Example 1 - Hello World

import pika, time

server = 'localhost'

# Establish a connection to the RabbitMQ server
connection = pika.Connection(pika.ConnectionParameters(server))

# Create a channel for communication over the connection
channel = connection.channel()

# Declare a queue named 'hello' (if it doesn't exist, create it)
channel.queue_declare(queue = 'hello', durable = True)

# Define a callback function to handle received messages
def callback(ch, method, properties, body):
    print(" [x] Received {}".format(body.decode())) # decode transforms bytes to string

# Register the callback; Pika receives messages in the background
channel.basic_consume(queue='hello', on_message_callback=callback, auto_ack=True)

print(' [*] Waiting for messages. To exit, press CTRL+C')

# Keep the program running while Pika receives messages in the background
try:
    while True: time.sleep(1)
except KeyboardInterrupt:
    print('\n [*] Stopping consumer')
finally:
    connection.close()
