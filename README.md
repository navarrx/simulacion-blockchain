# 🔗 Blockchain GeekCoin - Trabajo Práctico de Seguridad Informática II

## 📋 Descripción del Proyecto

Este proyecto implementa una **blockchain simple** en Python como parte de un trabajo práctico de Seguridad Informática II. La blockchain simula un sistema de criptomoneda llamado **GeekCoin (GC)** que demuestra los conceptos fundamentales de seguridad, inmutabilidad e integridad de datos.

## 🎯 Objetivos del Trabajo Práctico

- ✅ Crear un sistema Blockchain simple escrito en Python
- ✅ Utilizar la Blockchain con transacciones preestablecidas representadas como cadenas
- ✅ Probar la inmutabilidad de la Blockchain
- ✅ Demostrar conceptos de seguridad informática aplicados a blockchain

## 🏗️ Arquitectura del Sistema

### Componentes Principales

#### 1. **Clase `GeekCoinBlock`**
```python
class GeekCoinBlock:
    def __init__(self, previous_block_hash, transaction_list):
        self.previous_block_hash = previous_block_hash
        self.transaction_list = transaction_list
        self.block_data = f"{' - '.join(transaction_list)} - {previous_block_hash}"
        self.block_hash = hashlib.sha256(self.block_data.encode()).hexdigest()
```

**Funcionalidad:**
- Almacena transacciones y el hash del bloque anterior
- Genera automáticamente el hash del bloque usando SHA-256
- Crea una cadena de datos concatenada para el hash

#### 2. **Clase `Blockchain`**
```python
class Blockchain:
    def __init__(self):
        self.chain = []
        self.generate_genesis_block()
```

**Métodos principales:**
- `generate_genesis_block()`: Crea el bloque inicial (génesis)
- `create_block_from_transaction()`: Agrega nuevos bloques a la cadena
- `display_chain()`: Muestra toda la cadena de bloques
- `validate_chain()`: Valida la integridad de toda la cadena
- `get_block_by_index()`: Obtiene un bloque específico

## 🔐 Conceptos de Seguridad Implementados

### 1. **Inmutabilidad**
- Una vez que un bloque se agrega a la cadena, no puede modificarse
- Cualquier cambio en los datos genera un hash completamente diferente
- La cadena se rompe si se intenta modificar un bloque existente

### 2. **Integridad de Datos**
- Cada bloque contiene el hash del bloque anterior
- Se crea una cadena de confianza entre bloques
- La validación verifica que todos los enlaces sean correctos

### 3. **Hash Criptográfico (SHA-256)**
- Algoritmo unidireccional que genera identificadores únicos
- Un pequeño cambio en la entrada produce un hash radicalmente diferente
- Imposible de revertir (función hash)

### 4. **Validación de Cadena**
- Verifica que cada bloque tenga el hash correcto del bloque anterior
- Confirma que los hashes de los bloques sean correctos
- Detecta cualquier corrupción o modificación

## 🎬 Simulación en Tiempo Real

### Características de la Simulación

El programa está diseñado para ejecutarse de manera **secuencial y visual**, simulando el procesamiento en tiempo real:

#### **Funciones de Visualización:**
- `mostrar_paso()`: Pasos principales con delay de 1.5 segundos
- `mostrar_detalle()`: Detalles con delay de 0.8 segundos
- `mostrar_hash()`: Hashes con delay de 1.0 segundo

#### **Flujo de Ejecución:**

```
🔄 PASO 1: CREANDO TRANSACCIONES DE GEECKCOIN
   📋 Definiendo transacciones entre usuarios...
   📋 Transacción 1: George sends 3.1 GC to Joe
   📋 Transacción 2: Joe sends 2.5 GC to Adam
   ...

🔄 PASO 2: INICIALIZANDO LA BLOCKCHAIN
   📋 Creando nueva instancia de Blockchain...
   ✅ Blockchain creada exitosamente
   ✅ Bloque génesis generado automáticamente
   📦 Bloque Génesis:
   📋 Datos: Genesis Block - 0
   🔐 Hash: 39331a6a2ea1cf31a5014b2a7c9e8dfad82df0b0666e81ce04cf8173cc5aed3e

🔄 PASO 3: AGREGANDO PRIMER BLOQUE CON TRANSACCIONES
   📋 Procesando transacciones 1 y 2...
   📋 • George sends 3.1 GC to Joe
   📋 • Joe sends 2.5 GC to Adam
   📋 Creando nuevo bloque...
   ✅ Primer bloque agregado a la cadena
   ...

🔄 PASO 7: VALIDANDO LA INTEGRIDAD DE LA BLOCKCHAIN
   📋 Verificando que cada bloque tenga el hash correcto del bloque anterior...
   📋 Verificando que los hashes de los bloques sean correctos...
   ✅ ¡La blockchain es VÁLIDA! Todos los bloques están correctamente enlazados

🔄 PASO 8: DEMOSTRANDO LA INMUTABILIDAD
   📋 Creando una nueva blockchain con una transacción modificada...
   📋 Cambiando 'George sends 3.1 GC to Joe' por 'George sends 3.2 GC to Joe'
   🔍 Blockchain ORIGINAL - Hash del primer bloque:
   🔐 98cf363aecb33989aea0425a3c1287268bd86f63851bc08c0734a31db08506d5
   🔍 Blockchain MODIFICADA - Hash del primer bloque:
   🔐 7a990bf1d70230bf2dad6160496c0b3046da7a17b1281fd1d4c63d4eac58e78c
   🔍 ¿Los hashes son diferentes? True
   ✅ ¡PERFECTO! Un pequeño cambio en los datos genera un hash completamente diferente
   ✅ Esto demuestra la INMUTABILIDAD de la blockchain
```

## 📊 Transacciones de Ejemplo

El sistema procesa las siguientes transacciones de GeekCoin:

1. **George → Joe**: 3.1 GC
2. **Joe → Adam**: 2.5 GC
3. **Adam → Bob**: 1.2 GC
4. **Bob → Charlie**: 0.5 GC
5. **Charlie → David**: 0.2 GC
6. **David → Eric**: 0.1 GC

## 🚀 Cómo Ejecutar el Proyecto

### Requisitos
- Python 3.6 o superior
- Módulo `hashlib` (incluido en Python estándar)
- Módulo `time` (incluido en Python estándar)

### Instalación y Ejecución

1. **Clonar o descargar el proyecto:**
   ```bash
   git clone [URL_DEL_REPOSITORIO]
   cd tp-blockchain-seg2
   ```

2. **Ejecutar la blockchain:**
   ```bash
   python main.py
   ```

3. **Observar la simulación:**
   - El programa se ejecutará paso a paso
   - Cada paso se mostrará con delays temporales
   - Se puede seguir el proceso completo de creación de la blockchain

## 📁 Estructura del Proyecto

```
tp-blockchain-seg2/
├── main.py          # Archivo principal con la implementación completa
├── README.md        # Este archivo de documentación
└── .gitignore       # Archivos a ignorar en Git (si aplica)
```

## 🔍 Análisis de Resultados

### Ejemplo de Salida

```
🔗 CADENA DE BLOQUES COMPLETA 🔗
============================================================

📦 BLOQUE 1:
   📋 Datos: Genesis Block - 0
   🔐 Hash:  39331a6a2ea1cf31a5014b2a7c9e8dfad82df0b0666e81ce04cf8173cc5aed3e

📦 BLOQUE 2:
   📋 Datos: George sends 3.1 GC to Joe - Joe sends 2.5 GC to Adam - 39331a6a2ea1cf31a5014b2a7c9e8dfad82df0b0666e81ce04cf8173cc5aed3e
   🔐 Hash:  98cf363aecb33989aea0425a3c1287268bd86f63851bc08c0734a31db08506d5
   🔗 Hash anterior: 39331a6a2ea1cf31a5014b2a7c9e8dfad82df0b0666e81ce04cf8173cc5aed3e

📦 BLOQUE 3:
   📋 Datos: Adam sends 1.2 GC to Bob - Bob sends 0.5 GC to Charlie - 98cf363aecb33989aea0425a3c1287268bd86f63851bc08c0734a31db08506d5
   🔐 Hash:  6f1cfcc3082488b97db8fdf8ed33f9ac7519be3e285a37a6fcc2f1904f373589
   🔗 Hash anterior: 98cf363aecb33989aea0425a3c1287268bd86f63851bc08c0734a31db08506d5

📦 BLOQUE 4:
   📋 Datos: Charlie sends 0.2 GC to David - David sends 0.1 GC to Eric - 6f1cfcc3082488b97db8fdf8ed33f9ac7519be3e285a37a6fcc2f1904f373589
   🔐 Hash:  869df2f03c9860767d35b30a46233fbeea89a3000ae5019d1491e3829d1ab929
   🔗 Hash anterior: 6f1cfcc3082488b97db8fdf8ed33f9ac7519be3e285a37a6fcc2f1904f373589
```

## 🎓 Conceptos Educativos Demostrados

### 1. **Criptografía Aplicada**
- Uso de funciones hash SHA-256
- Generación de identificadores únicos
- Propiedades de las funciones hash unidireccionales

### 2. **Integridad de Datos**
- Verificación de integridad mediante hashes
- Detección de modificaciones no autorizadas
- Cadena de confianza entre bloques

### 3. **Inmutabilidad**
- Imposibilidad de modificar bloques existentes
- Efecto cascada de las modificaciones
- Demostración práctica de la inmutabilidad

### 4. **Validación de Sistemas**
- Verificación automática de la integridad
- Detección de corrupción de datos
- Validación de la cadena completa

## 🔧 Posibles Mejoras Futuras

- **Prueba de Trabajo (Proof of Work)**: Implementar minería de bloques
- **Transacciones más complejas**: Estructuras de datos más elaboradas
- **Consenso distribuido**: Múltiples nodos validando transacciones
- **Interfaz gráfica**: Visualización más atractiva de la blockchain
- **Persistencia**: Guardar la blockchain en archivos
- **API REST**: Interfaz para interactuar con la blockchain

## 📚 Referencias y Bibliografía

- **Building a Blockchain With Python** - Tutorial base utilizado
- **SHA-256 Algorithm** - Estándar criptográfico utilizado
- **Blockchain Fundamentals** - Conceptos de seguridad implementados
- **Python Documentation** - Módulos `hashlib` y `time`

## 👨‍💻 Autor

**Estudiante de Seguridad Informática II**
- **Materia**: Seguridad Informática II
- **Trabajo Práctico**: Implementación de Blockchain
- **Fecha**: 2024

---

## 🎉 Conclusión

Este proyecto demuestra exitosamente los conceptos fundamentales de blockchain aplicados a la seguridad informática. La implementación incluye:

- ✅ **Inmutabilidad** de los datos
- ✅ **Integridad** mediante hashes criptográficos
- ✅ **Validación** automática de la cadena
- ✅ **Simulación visual** del proceso
- ✅ **Demostración práctica** de los conceptos

La blockchain GeekCoin funciona correctamente y cumple con todos los objetivos del trabajo práctico, proporcionando una base sólida para entender los principios de seguridad en sistemas blockchain.

---

*Para más información sobre el proyecto o consultas técnicas, revisar el código fuente en `main.py`*
