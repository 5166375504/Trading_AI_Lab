class NotificationManager:

    def send_email(self):
        print("Correo enviado.")

    def send_telegram(self):
        print("Mensaje enviado por Telegram.")


if __name__ == "__main__":
    notification = NotificationManager()
    notification.send_email()
    notification.send_telegram()