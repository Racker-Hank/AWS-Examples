import base64

# Precompute the 256-entry lookup table for reflected polynomial 0x9a6c9329ac4bc9b5
POLY = 0x9A6C9329AC4BC9B5
TABLE = []
for i in range(256):
    crc = i
    for _ in range(8):
        crc = (crc >> 1) ^ POLY if (crc & 1) else (crc >> 1)
    TABLE.append(crc)

def file_crc64nvme_pure(filepath: str, chunk_size: int = 65536) -> tuple[int, str]:
    crc = 0xFFFFFFFFFFFFFFFF
    with open(filepath, "rb") as f:
        while chunk := f.read(chunk_size):
            for byte in chunk:
                crc = TABLE[(crc ^ byte) & 0xFF] ^ (crc >> 8)
    
    final_crc = crc ^ 0xFFFFFFFFFFFFFFFF
    b64_digest = base64.b64encode(final_crc.to_bytes(8, byteorder="big")).decode("utf-8")
    return final_crc, b64_digest

print(file_crc64nvme_pure("myfile.txt"))
print(file_crc64nvme_pure("myfile.txt")[1] == "JBpA4WchXaM=")