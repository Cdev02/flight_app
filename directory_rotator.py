from datetime import datetime, timedelta
from io import StringIO

class ADLSDirectoryRotator:
    def __init__(self, base_path="flightaware_data", rotation_minutes=5):
        self.base_path = base_path
        self.rotation_minutes = rotation_minutes
        self.current_slot = None
        self.buffer = StringIO()
        self.container_client = get_container_client()
        self.directory_client = None
        self.last_rotation = None
        self.file_path = None

        # Crear primer directorio al instanciar
        self.rotate_directory(force=True)

    def get_current_timeslot(self):
        """Devuelve el timestamp redondeado al múltiplo más cercano de N minutos."""
        now = datetime.utcnow()
        floored = now - timedelta(
            minutes=now.minute % self.rotation_minutes,
            seconds=now.second,
            microseconds=now.microsecond
        )
        return floored.strftime("%Y-%m-%dT%H-%M-%S")

    def rotate_directory(self, force=False):
        """Crea un nuevo directorio si se cumple la ventana de tiempo o si se fuerza."""
        now = datetime.utcnow()
        if force or self.last_rotation is None or (now - self.last_rotation).total_seconds() >= self.rotation_minutes * 60:
            # Si ya hay datos en buffer, súbelos antes de rotar (solo si no es la primera vez)
            if not force and self.buffer.tell() > 0:
                self.directory_client.upload_file("messages.jsonl", self.buffer.getvalue(), overwrite=True)
                print(f"Datos guardados en {self.file_path}")

            # Rotar: crear nuevo directorio
            self.current_slot = self.get_current_timeslot()
            full_directory_path = f"{self.base_path}/{self.current_slot}"
            self.directory_client = get_directory_client(self.container_client, full_directory_path)
            self.file_path = f"{full_directory_path}/messages.jsonl"
            self.buffer = StringIO()
            self.last_rotation = now

            print(f"Nuevo directorio creado: {full_directory_path}")
