import asyncio
from aiosmtpd.controller import Controller

class CustomSMTPHandler:

    async def handle_CONNECT(self, server, session, envelope):
        """Handles the initial connection."""
        print(f"Connection attempt from {session.peer[0]}:{session.peer[1]}")
        print(f"Session ID: {session.id}")
        return '220 Welcome to Python SMTP Server'

    async def handle_MAIL(self, server, session, envelope, address, mail_options):
        """Handles the MAIL FROM command."""
        print(f"Mail from: {address}")
        print(f"Session ID: {session.id}")
        envelope.mail_from = address
        return '250 OK'

    async def handle_RCPT(self, server, session, envelope, address, rcpt_options):
        """Handles the RCPT TO command."""
        print(f"Recipient: {address}")
        print(f"Session ID: {session.id}")
        envelope.rcpt_tos.append(address)
        return '250 OK'

    async def handle_DATA(self, server, session, envelope):
        """Handles the email data itself."""
        email_data = envelope.content.decode('utf-8', errors='ignore')
        print(f"Received data chunk:\n--BEGIN DATA--\n{email_data}\n--END DATA--")
        print('End of data stream')
        return '250 Message accepted for delivery'

async def main():
    handler = CustomSMTPHandler()
    controller = Controller(handler, hostname='0.0.0.0', port=25)
    
    controller.start()
    print("SMTP server is listening on port 25")
    
    try:
        while True:
            await asyncio.sleep(1)
    except KeyboardInterrupt:
        print("Stopping server.")
    finally:
        controller.stop()

if __name__ == '__main__':
    asyncio.run(main())