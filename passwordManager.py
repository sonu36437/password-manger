import json
from cryptography.fernet import Fernet
from pathlib import Path


class PasswordManager:
    def __init__(self, key_file='secret.key', data_file='passwords.json'):
        self.key_file = Path(key_file)
        self.data_file = Path(data_file)
        self.key = self.load_key()
        self.cipher = Fernet(self.key)
        self.passwords = self.load_passwords()

    def load_key(self):
        if not self.key_file.exists():
            key = Fernet.generate_key()
            with open(self.key_file, 'wb') as f:
                f.write(key)
            return key
        with open(self.key_file, 'rb') as f:
            return f.read()

    def load_passwords(self):
        if not self.data_file.exists():
            return {}
        with open(self.data_file, 'r') as f:
            encrypted_data = json.load(f)

        decrypted_data = {}
        for k, v in encrypted_data.items():
            decrypted_data[k] = self.cipher.decrypt(v.encode()).decode()

        return decrypted_data

    def save_passwords(self):
        encrypted_data = {}
        for k, v in self.passwords.items():
            encrypted_data[k] = self.cipher.encrypt(v.encode()).decode()

        with open(self.data_file, 'w') as f:
            json.dump(encrypted_data, f, indent=4)

    def add_password(self, service, password):
        self.passwords[service] = password
        self.save_passwords()

    def get_password(self, service):
        return self.passwords.get(service, None)

    def delete_password(self, service):
        if service in self.passwords:
            del self.passwords[service]
            self.save_passwords()

 
    def view_all_passwords(self):
        if not self.passwords:
            print("No passwords saved.")
            return

        for service, password in self.passwords.items():
            print(service, ":", password)

    def search_password(self, service):
        if service in self.passwords:
            print(service, "password:", self.passwords[service])
        else:
            print("Service not found.")


    def update_password(self, service, new_password):
        if service in self.passwords:
            self.passwords[service] = new_password
            self.save_passwords()
            print("Password updated.")
        else:
            print("Service not found.")


