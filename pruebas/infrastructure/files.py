from datetime import datetime

class File:
    def __init__(self, filename: str = "ENTRADAS.txt"):
        self.filename = filename

    def log(self, data: dict):
        with open(self.filename, "a", encoding="utf-8") as f:
            linea = (
                f"id={data.get('id')} | "
                f"producto={data.get('producto')} | "
                f"cantidad={data.get('cantidad')} | "
            )
            f.write(linea)