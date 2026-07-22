# Unit Converter CLI
A simple extensible command-line unit converter written in Python.
Supports multiple unit cateories and uses an object-oriented "Converter" class for clean structure and easy expansion

## Features
- Converts between common units (length, mass, temperature)
- Object-oriented design for easy extension
- simple command-line interface
- Clear validation and error messages

## Usage
```python cli.py 32 F C```
```python cli.py 100 cm m```

## Installation
```git clone https://github.com/freddieyclrm-star/unit-converter-cli.git```
```cd unit-converter-cli```
Requires Python 3.

## Project Structre
```converter.py # The converter class```
```cli.py # Command-line interface```
```units.py # Unit definitions```
```README.md # Documentation```

## Supported Units
- Length
- Temperature
- Mass
- Speed
- Volume
- Time
- Area
- Pressure
- Energy

## License
MIT License
