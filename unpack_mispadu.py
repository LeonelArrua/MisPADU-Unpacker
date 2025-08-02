import ctypes

def isValid(deofuscated_payload):
        s = "This program must be run under Win32"
        if s.encode("utf-8") in deofuscated_payload:
            print("Payload if successfull unpacket/deofuscated")
            return True
        else:
            return False

def deobfuscate_payload(file_path):
    """Deofuscate MisPADU Payload."""
    with open(file_path, 'rb') as _File:  
        _File.seek(0, 2)  # SEEK_END (2)
        file_size = _File.tell()      
        # Point to init to the file
        _File.seek(0, 0)        
        #  Read content
        obfuscated_payload = bytearray(_File.read(file_size)) 
    # Extract first byte
    cVar2 = obfuscated_payload[0]
    # Create the deofuscated payload array
    deobfuscated_payload = bytearray(file_size - 1)  
    # Deofuscate algoritm (bucle principal)
    Counter = 0  # Seed 0-9
    for i in range(1, file_size - 1):
        # Current byte of the payload
        current_byte = obfuscated_payload[i]
        #  (byte - first_byte) - counter
        deobfuscated_byte = (current_byte - cVar2) - Counter
        # Checks overflow
        deobfuscated_byte &= 0xFF  
        # Save deofuscated byte
        deobfuscated_payload[i - 2] = deobfuscated_byte    
        Counter = (Counter + 1) % 10
    # Return payload like a array of bytes.
    return bytes(deobfuscated_payload)

if __name__ == "__main__":
    import sys
    if len(sys.argv) != 2:
        print(f"Use: {sys.argv[0]} <ofuscated_file>")
        sys.exit(1)
    try:
        deofuscatedMisPADU = deobfuscate_payload(sys.argv[1])
        if isValid(deofuscatedMisPADU):
            with open('deofuscatedMisPADU.bin', 'wb') as f:
                f.write(deofuscatedMisPADU)
                print(f"Payload saved in 'deofuscatedMisPADU.bin'")
                print(f"Size: {len(deofuscatedMisPADU)} bytes")
        else:
            print(f"Something goes wrong")

    except Exception as e:
        print(f"Error: {e}")
