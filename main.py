from bleak import BleakClient, BleakScanner, BleakGATTCharacteristic
import asyncio

# Variables definidas en el código de C del ejemplo
DEV_NAME = "Byte Store"
CHR_UUID = "88776655-8877-6655-8877-665588776655"

async def main():
    # Busca el dispositivo 
    device = await BleakScanner.find_device_by_name(DEV_NAME)

    if device is None:
        print(f"Dispositivo \"{DEV_NAME}\" no encontrado")
        return

    # Este bloque inicia la conección, cuando el bloque se termina la conección se cierra
    async with BleakClient(device) as client: 
        print(f"Conectado a {client.name} con dirección {client.address}")

        # Imprimir los servicios del dispositivo con sus caracteristicas
        print("\nServicios del dispositivo: ")
        for service in client.services:
            print(f"- Servicio \"{service.description}\" - {service.uuid}:")

            for char in service.characteristics:
                print(f"  - characteristica \"{char.description}\" - {char.uuid}")

            print()

        def notify_callback(sender: BleakGATTCharacteristic, data: bytearray):
            print(f"Notificación recibida: {int.from_bytes(data[:1])}")

        await client.write_gatt_char(CHR_UUID, int.to_bytes(5, length=1))
        await asyncio.sleep(1)

        await client.start_notify(CHR_UUID, notify_callback)
        await asyncio.sleep(1)

        await client.write_gatt_char(CHR_UUID, int.to_bytes(114, length=1))
        await asyncio.sleep(1)

        await client.write_gatt_char(CHR_UUID, int.to_bytes(78, length=1))
        await asyncio.sleep(1)

        await client.stop_notify(CHR_UUID)


asyncio.run(main())
