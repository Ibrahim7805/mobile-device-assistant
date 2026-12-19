from app.services.extraction import extract_device

result = extract_device(
    """
    I bought a Samsung Galaxy S24 Ultra.
    It was released in 2024.
    It has a 6.8 inch Dynamic AMOLED display,
    5000 mAh battery, and 200MP camera.
    It is a flagship device.
    """
)

print(result)
print(type(result))
print(result.model_dump())