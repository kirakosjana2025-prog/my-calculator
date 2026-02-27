import importlib.metadata
import sys


"""Проверяет, установлен ли пакет, и возвращает его версию"""
def check_package(package_name):
    try:
        version = importlib.metadata.version(package_name)
        return version
    except importlib.metadata.PackageNotFoundError:
        return None

def main():
    print("Проверка установленных пакетов:")
    print("-" * 40)
    required_packages = ['requests', 'click']
    
    all_installed = True
    
    for package in required_packages:
        version = check_package(package)
        if version:
            print(f"{package}: {version}")
        else:
            print(f"{package}: НЕ УСТАНОВЛЕН!")
            all_installed = False
    
    print("-" * 40)
    
    if all_installed:
        print("Все пакеты!")
        return 0
    else:
        print("ОШИБКА")
        return 1

if __name__ == "__main__":
    sys.exit(main())
