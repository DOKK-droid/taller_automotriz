from setuptools import find_packages, setup


with open("requirements.txt", "r", encoding="utf-8") as f:
    install_requires = [line.strip() for line in f if line.strip() and not line.startswith("#")]


setup(
    name="taller_automotriz",
    version="0.0.1",
    description="Aplicacion personalizada para gestion de taller automotriz en ERPNext/Frappe v16",
    author="Taller Automotriz",
    author_email="admin@example.com",
    packages=find_packages(),
    include_package_data=True,
    zip_safe=False,
    install_requires=install_requires,
)

