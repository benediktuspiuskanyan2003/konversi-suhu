# Program Konversi Suhu
# Konversi antara Celsius, Fahrenheit, dan Kelvin
# Menggunakan fungsi untuk modularitas

def celsius_to_fahrenheit(c):
    """Konversi Celsius ke Fahrenheit"""
    return (c * 9/5) + 32

def celsius_to_kelvin(c):
    """Konversi Celsius ke Kelvin"""
    return c + 273.15

def fahrenheit_to_celsius(f):
    """Konversi Fahrenheit ke Celsius"""
    return (f - 32) * 5/9

def fahrenheit_to_kelvin(f):
    """Konversi Fahrenheit ke Kelvin"""
    return (f - 32) * 5/9 + 273.15

def kelvin_to_celsius(k):
    """Konversi Kelvin ke Celsius"""
    return k - 273.15

def kelvin_to_fahrenheit(k):
    """Konversi Kelvin ke Fahrenheit"""
    return (k - 273.15) * 9/5 + 32

def main():
    print("=== Program Konversi Suhu ===")
    print("Pilih jenis konversi:")
    print("1. Celsius ke Fahrenheit")
    print("2. Celsius ke Kelvin")
    print("3. Fahrenheit ke Celsius")
    print("4. Fahrenheit ke Kelvin")
    print("5. Kelvin ke Celsius")
    print("6. Kelvin ke Fahrenheit")

    pilihan = input("Masukkan pilihan (1-6): ")

    if pilihan == '1':
        c = float(input("Masukkan suhu (°C): "))
        print(f"Hasil: {celsius_to_fahrenheit(c):.2f} °F")
    elif pilihan == '2':
        c = float(input("Masukkan suhu (°C): "))
        print(f"Hasil: {celsius_to_kelvin(c):.2f} K")
    elif pilihan == '3':
        f = float(input("Masukkan suhu (°F): "))
        print(f"Hasil: {fahrenheit_to_celsius(f):.2f} °C")
    elif pilihan == '4':
        f = float(input("Masukkan suhu (°F): "))
        print(f"Hasil: {fahrenheit_to_kelvin(f):.2f} K")
    elif pilihan == '5':
        k = float(input("Masukkan suhu (K): "))
        print(f"Hasil: {kelvin_to_celsius(k):.2f} °C")
    elif pilihan == '6':
        k = float(input("Masukkan suhu (K): "))
        print(f"Hasil: {kelvin_to_fahrenheit(k):.2f} °F")
    else:
        print("Pilihan tidak valid!")

if __name__ == "__main__":
    main()
