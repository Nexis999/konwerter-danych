#!/usr/bin/env python3
"""
Konwerter danych: XML <-> JSON <-> YAML
Sposób użycia: converter.exe pathFile1.x pathFile2.y
"""

import sys
import json
import os

# Task1: Parsowanie argumentów


def parse_arguments():
    """Parsuje i weryfikuje argumenty wiersza poleceń."""
    if len(sys.argv) != 3:
        print("Błąd: Nieprawidłowa liczba argumentów.")
        print("Użycie: converter.exe pathFile1.x pathFile2.y")
        print("Obsługiwane formaty: .json, .xml, .yml, .yaml")
        sys.exit(1)

    input_path = sys.argv[1]
    output_path = sys.argv[2]

    supported = {'.json', '.xml', '.yml', '.yaml'}

    input_ext = os.path.splitext(input_path)[1].lower()
    output_ext = os.path.splitext(output_path)[1].lower()

    if input_ext not in supported:
        print(f"Błąd: Nieobsługiwany format wejściowy '{input_ext}'.")
        print(f"Obsługiwane formaty: {', '.join(supported)}")
        sys.exit(1)

    if output_ext not in supported:
        print(f"Błąd: Nieobsługiwany format wyjściowy '{output_ext}'.")
        print(f"Obsługiwane formaty: {', '.join(supported)}")
        sys.exit(1)

    if not os.path.isfile(input_path):
        print(f"Błąd: Plik wejściowy '{input_path}' nie istnieje.")
        sys.exit(1)

    return input_path, output_path, input_ext, output_ext

# Task2: Wczytywanie z JSON


def load_json(path):
    """Wczytuje dane z pliku .json i weryfikuje poprawność składni."""
    try:
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read()
        if not content.strip():
            print(f"Błąd: Plik '{path}' jest pusty.")
            sys.exit(1)
        data = json.loads(content)
        print(f"Pomyślnie wczytano plik JSON: '{path}'")
        return data
    except json.JSONDecodeError as e:
        print(f"Błąd składni JSON w pliku '{path}': {e}")
        sys.exit(1)
    except (OSError, IOError) as e:
        print(f"Błąd odczytu pliku '{path}': {e}")
        sys.exit(1)

# Task3: Zapis do JSON


def save_json(data, path):
    """Zapisuje dane do pliku w formacie .json."""
    try:
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
        print(f"Pomyślnie zapisano plik JSON: '{path}'")
    except (OSError, IOError) as e:
        print(f"Błąd zapisu pliku '{path}': {e}")
        sys.exit(1)
    except (TypeError, ValueError) as e:
        print(f"Błąd serializacji danych do JSON: {e}")
        sys.exit(1)

# Task4: Wczytywanie z YAML


def load_yaml(path):
    """Wczytuje dane z pliku .yml/.yaml i weryfikuje poprawność składni."""
    try:
        import yaml
    except ImportError:
        print("Błąd: Biblioteka 'pyyaml' nie jest zainstalowana.")
        print("Uruchom: pip install pyyaml")
        sys.exit(1)
    try:
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read()
        if not content.strip():
            print(f"Błąd: Plik '{path}' jest pusty.")
            sys.exit(1)
        data = yaml.safe_load(content)
        if data is None:
            print(f"Błąd: Plik '{path}' nie zawiera poprawnych danych YAML.")
            sys.exit(1)
        print(f"Pomyślnie wczytano plik YAML: '{path}'")
        return data
    except yaml.YAMLError as e:
        print(f"Błąd składni YAML w pliku '{path}': {e}")
        sys.exit(1)
    except (OSError, IOError) as e:
        print(f"Błąd odczytu pliku '{path}': {e}")
        sys.exit(1)

# Task5: Zapis do YAML


def save_yaml(data, path):
    """Zapisuje dane do pliku w formacie .yml/.yaml."""
    try:
        import yaml
    except ImportError:
        print("Błąd: Biblioteka 'pyyaml' nie jest zainstalowana.")
        print("Uruchom: pip install pyyaml")
        sys.exit(1)
    try:
        with open(path, 'w', encoding='utf-8') as f:
            yaml.dump(data, f, allow_unicode=True,
                      default_flow_style=False, sort_keys=False)
        print(f"Pomyślnie zapisano plik YAML: '{path}'")
    except (OSError, IOError) as e:
        print(f"Błąd zapisu pliku '{path}': {e}")
        sys.exit(1)
    except yaml.YAMLError as e:
        print(f"Błąd serializacji danych do YAML: {e}")
        sys.exit(1)

# Task6: Wczytywanie z XML


def load_xml(path):
    """Wczytuje dane z pliku .xml i weryfikuje poprawność składni."""
    try:
        import xml.etree.ElementTree as ET
    except ImportError:
        print("Błąd: Brak biblioteki 'xml.etree.ElementTree'.")
        sys.exit(1)

    def element_to_dict(element):
        """Rekurencyjnie konwertuje element XML na słownik."""
        result = {}

        # Atrybuty elementu
        if element.attrib:
            result['@attributes'] = element.attrib

        # Tekst elementu
        if element.text and element.text.strip():
            if len(element) == 0 and not element.attrib:
                return element.text.strip()
            result['#text'] = element.text.strip()

        # Elementy potomne
        children = {}
        for child in element:
            child_data = element_to_dict(child)
            if child.tag in children:
                if not isinstance(children[child.tag], list):
                    children[child.tag] = [children[child.tag]]
                children[child.tag].append(child_data)
            else:
                children[child.tag] = child_data
        result.update(children)

        return result if result else None

    try:
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read()
        if not content.strip():
            print(f"Błąd: Plik '{path}' jest pusty.")
            sys.exit(1)
        tree = ET.parse(path)
        root = tree.getroot()
        data = {root.tag: element_to_dict(root)}
        print(f"Pomyślnie wczytano plik XML: '{path}'")
        return data
    except ET.ParseError as e:
        print(f"Błąd składni XML w pliku '{path}': {e}")
        sys.exit(1)
    except (OSError, IOError) as e:
        print(f"Błąd odczytu pliku '{path}': {e}")
        sys.exit(1)

# Task7: Zapis do XML


def save_xml(data, path):
    """Zapisuje dane do pliku w formacie .xml."""
    try:
        import xml.etree.ElementTree as ET
        from xml.dom import minidom
    except ImportError:
        print("Błąd: Brak biblioteki 'xml.etree.ElementTree'.")
        sys.exit(1)

    def dict_to_element(tag, value, parent=None):
        """Rekurencyjnie konwertuje słownik na element XML."""
        if parent is not None:
            element = ET.SubElement(parent, tag)
        else:
            element = ET.Element(tag)

        if isinstance(value, dict):
            for key, val in value.items():
                if key == '@attributes':
                    for attr_key, attr_val in val.items():
                        element.set(attr_key, str(attr_val))
                elif key == '#text':
                    element.text = str(val)
                elif isinstance(val, list):
                    for item in val:
                        dict_to_element(key, item, element)
                else:
                    dict_to_element(key, val, element)
        elif isinstance(value, list):
            for item in value:
                dict_to_element(tag, item, parent)
            return None
        else:
            element.text = str(value) if value is not None else ''

        return element

    try:
        if not isinstance(data, dict) or len(data) != 1:
            # Zawiń dane w korzeń jeśli brak jednego klucza
            root_tag = 'root'
            root_data = data
        else:
            root_tag, root_data = next(iter(data.items()))

        root = dict_to_element(root_tag, root_data)
        if root is None:
            root = ET.Element('root')

        xml_str = ET.tostring(root, encoding='unicode')
        pretty_xml = minidom.parseString(xml_str).toprettyxml(indent="    ")
        # Usuń zbędną linię XML declaration duplikat
        lines = pretty_xml.split('\n')
        final_xml = '\n'.join(lines)

        with open(path, 'w', encoding='utf-8') as f:
            f.write(final_xml)
        print(f"Pomyślnie zapisano plik XML: '{path}'")
    except (OSError, IOError) as e:
        print(f"Błąd zapisu pliku '{path}': {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Błąd serializacji danych do XML: {e}")
        sys.exit(1)


def load_file(path, ext):
    """Wczytuje plik w odpowiednim formacie."""
    if ext == '.json':
        return load_json(path)
    elif ext in ('.yml', '.yaml'):
        return load_yaml(path)
    elif ext == '.xml':
        return load_xml(path)


def save_file(data, path, ext):
    """Zapisuje dane do pliku w odpowiednim formacie."""
    if ext == '.json':
        save_json(data, path)
    elif ext in ('.yml', '.yaml'):
        save_yaml(data, path)
    elif ext == '.xml':
        save_xml(data, path)


def main():
    print("=== Konwerter danych XML/JSON/YAML ===")
    input_path, output_path, input_ext, output_ext = parse_arguments()

    print(f"\nFormat wejściowy : {input_ext}")
    print(f"Format wyjściowy : {output_ext}")
    print(f"Plik wejściowy   : {input_path}")
    print(f"Plik wyjściowy   : {output_path}")
    print()

    # Wczytaj dane
    data = load_file(input_path, input_ext)

    # Zapisz dane
    save_file(data, output_path, output_ext)

    print(f"\nKonwersja zakończona pomyślnie: '{input_path}' -> '{output_path}'")


if __name__ == '__main__':
    main()
