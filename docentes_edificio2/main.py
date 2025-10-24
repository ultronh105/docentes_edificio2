#!/usr/bin/env python3
"""
Generador de archivos JSON, YAML y XML para docentes del Edificio 2.
"""

import csv
import json
import os
import sys
from xml.etree.ElementTree import Element, SubElement, tostring
import xml.dom.minidom
import yaml

CSV_FILENAME = "docentes_edificio2.csv"
JSON_FILENAME = "docentes_edificio2.json"
YAML_FILENAME = "docentes_edificio2.yaml"
XML_FILENAME = "docentes_edificio2.xml"

def read_csv(path):
    docentes = []
    with open(path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            doc = {
                'numero_empleado': row.get('numero_empleado', '').strip(),
                'nombre': row.get('nombre', '').strip(),
                'especialidad': row.get('especialidad', '').strip()
            }
            docentes.append(doc)
    return docentes

def validate(docentes):
    ok = []
    errors = []
    for i, d in enumerate(docentes, start=1):
        ne = d.get('numero_empleado')
        nombre = d.get('nombre')
        esp = d.get('especialidad')
        if not (ne and nombre and esp):
            errors.append({'index': i, 'item': d, 'reason': 'Faltan campos'})
        else:
            ok.append({'numero_empleado': ne, 'nombre': nombre, 'especialidad': esp})
    return ok, errors

def write_json(docentes):
    with open(JSON_FILENAME, 'w', encoding='utf-8') as f:
        json.dump({'edificio': 2, 'docentes': docentes}, f, ensure_ascii=False, indent=2)

def write_yaml(docentes):
    with open(YAML_FILENAME, 'w', encoding='utf-8') as f:
        yaml.safe_dump({'edificio': 2, 'docentes': docentes}, f, sort_keys=False, allow_unicode=True)

def write_xml(docentes):
    root = Element('edificio')
    root.set('numero', '2')
    lista = SubElement(root, 'docentes')
    for d in docentes:
        docente_el = SubElement(lista, 'docente')
        SubElement(docente_el, 'numero_empleado').text = d['numero_empleado']
        SubElement(docente_el, 'nombre').text = d['nombre']
        SubElement(docente_el, 'especialidad').text = d['especialidad']

    xml_str = xml.dom.minidom.parseString(tostring(root, 'utf-8')).toprettyxml(indent="  ")
    with open(XML_FILENAME, 'w', encoding='utf-8') as f:
        f.write(xml_str)

def main():
    print("🚀 Iniciando generación de archivos...")

    if os.path.exists(CSV_FILENAME):
        print(f"Leyendo datos desde {CSV_FILENAME} ...")
        docentes = read_csv(CSV_FILENAME)
    else:
        print(f"No se encontró {CSV_FILENAME}. Usando datos de ejemplo (ficticios).")
        docentes = [
            {'numero_empleado': '1501', 'nombre': 'Patricia Guadalupe Mora Gonzales', 'especialidad': 'Entornos'},
            {'numero_empleado': '1852', 'nombre': 'Jose Luis F. Leandro', 'especialidad': 'Redes'},
            {'numero_empleado': '1043', 'nombre': 'Alan de Jesus Diaz Flores', 'especialidad': 'Software'},
        ]

    valid, errors = validate(docentes)

    if errors:
        print("⚠️ Se encontraron errores en algunos registros:")
        for e in errors:
            print(f" - índice {e['index']}: {e['item']}  -> {e['reason']}")

    if not valid:
        print("❌ No hay registros válidos para exportar. Abortando.")
        sys.exit(1)

    print(f"Generando archivos con {len(valid)} registros válidos...")
    write_json(valid)
    write_yaml(valid)
    write_xml(valid)
    print("✅ Archivos generados correctamente.")

if __name__ == '__main__':
    print("✅ El programa se está ejecutando correctamente.")
    main()
