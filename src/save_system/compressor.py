"""
Kompression für Speicherdateien
Reduziert Speicherplatzverbrauch und ermöglicht schnellere Backups
"""

import zlib
import json
import base64
from typing import Dict, Any, Optional


class SaveCompressor:
    """Komprimiert und dekomprimiert Speicherdaten"""

    # Kompressionsstufen (1-9, höher = mehr Kompression aber langsamer)
    COMPRESSION_LEVEL = 6

    @staticmethod
    def compress_data(data: Dict[str, Any]) -> bytes:
        """
        Komprimiert Spielstand-Daten

        Args:
            data: Dictionary mit Spielstand-Daten

        Returns:
            bytes: Komprimierte Daten
        """
        try:
            # Konvertiere zu JSON-String
            json_string = json.dumps(data, ensure_ascii=False, separators=(',', ':'))
            json_bytes = json_string.encode('utf-8')

            # Komprimiere mit zlib
            compressed = zlib.compress(json_bytes, level=SaveCompressor.COMPRESSION_LEVEL)

            return compressed

        except Exception as e:
            raise ValueError(f"Kompression fehlgeschlagen: {e}")

    @staticmethod
    def decompress_data(compressed_data: bytes) -> Dict[str, Any]:
        """
        Dekomprimiert Spielstand-Daten

        Args:
            compressed_data: Komprimierte Bytes

        Returns:
            Dict: Dekomprimierte Spielstand-Daten
        """
        try:
            # Dekomprimiere
            decompressed = zlib.decompress(compressed_data)

            # Parse JSON
            json_string = decompressed.decode('utf-8')
            data = json.loads(json_string)

            return data

        except zlib.error as e:
            raise ValueError(f"Dekompression fehlgeschlagen (beschädigte Daten?): {e}")
        except json.JSONDecodeError as e:
            raise ValueError(f"JSON-Parsing fehlgeschlagen: {e}")
        except Exception as e:
            raise ValueError(f"Dekompression fehlgeschlagen: {e}")

    @staticmethod
    def compress_to_base64(data: Dict[str, Any]) -> str:
        """
        Komprimiert Daten und kodiert als Base64-String
        Nützlich für Export/Import von Spielständen

        Args:
            data: Dictionary mit Spielstand-Daten

        Returns:
            str: Base64-kodierter komprimierter String
        """
        try:
            compressed = SaveCompressor.compress_data(data)
            encoded = base64.b64encode(compressed).decode('ascii')
            return encoded

        except Exception as e:
            raise ValueError(f"Base64-Kompression fehlgeschlagen: {e}")

    @staticmethod
    def decompress_from_base64(encoded_string: str) -> Dict[str, Any]:
        """
        Dekodiert Base64-String und dekomprimiert Daten

        Args:
            encoded_string: Base64-kodierter String

        Returns:
            Dict: Dekomprimierte Spielstand-Daten
        """
        try:
            compressed = base64.b64decode(encoded_string.encode('ascii'))
            data = SaveCompressor.decompress_data(compressed)
            return data

        except Exception as e:
            raise ValueError(f"Base64-Dekompression fehlgeschlagen: {e}")

    @staticmethod
    def get_compression_stats(original_data: Dict[str, Any], compressed_data: bytes) -> Dict[str, Any]:
        """
        Berechnet Kompressionsstatistiken

        Args:
            original_data: Original-Daten
            compressed_data: Komprimierte Daten

        Returns:
            Dict mit Statistiken
        """
        # Berechne Größe der unkomprimierten Daten
        json_string = json.dumps(original_data, ensure_ascii=False)
        original_size = len(json_string.encode('utf-8'))
        compressed_size = len(compressed_data)

        # Berechne Kompressionsrate
        compression_ratio = (1 - (compressed_size / original_size)) * 100 if original_size > 0 else 0

        return {
            'original_size_bytes': original_size,
            'compressed_size_bytes': compressed_size,
            'compression_ratio_percent': round(compression_ratio, 2),
            'space_saved_bytes': original_size - compressed_size
        }

    @staticmethod
    def verify_integrity(compressed_data: bytes) -> bool:
        """
        Verifiziert die Integrität komprimierter Daten

        Args:
            compressed_data: Zu verifizierende Daten

        Returns:
            bool: True wenn Daten intakt, False sonst
        """
        try:
            # Versuche zu dekomprimieren
            SaveCompressor.decompress_data(compressed_data)
            return True
        except:
            return False

    @staticmethod
    def create_checksum(data: bytes) -> str:
        """
        Erstellt eine Prüfsumme für Daten

        Args:
            data: Daten für Prüfsumme

        Returns:
            str: CRC32-Prüfsumme als Hex-String
        """
        checksum = zlib.crc32(data) & 0xffffffff
        return format(checksum, '08x')

    @staticmethod
    def verify_checksum(data: bytes, expected_checksum: str) -> bool:
        """
        Verifiziert eine Prüfsumme

        Args:
            data: Zu verifizierende Daten
            expected_checksum: Erwartete Prüfsumme

        Returns:
            bool: True wenn Prüfsumme übereinstimmt
        """
        actual_checksum = SaveCompressor.create_checksum(data)
        return actual_checksum == expected_checksum.lower()
