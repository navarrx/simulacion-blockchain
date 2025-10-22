# main.py file
"""
A simple Blockchain in Python
"""
import hashlib

class GeekCoinBlock:
    def __init__(self, previous_block_hash, transaction_list):
        self.previous_block_hash = previous_block_hash
        self.transaction_list = transaction_list
        self.block_data = f"{' - '.join(transaction_list)} - {previous_block_hash}"
        self.block_hash = hashlib.sha256(self.block_data.encode()).hexdigest()

class Blockchain:
    def __init__(self):
        self.chain = []
        self.generate_genesis_block()
    
    def generate_genesis_block(self):
        self.chain.append(GeekCoinBlock("0", ['Genesis Block']))
    
    def create_block_from_transaction(self, transaction_list):
        previous_block_hash = self.last_block.block_hash
        self.chain.append(GeekCoinBlock(previous_block_hash, transaction_list))
    
    def display_chain(self):
        for i in range(len(self.chain)):
            print(f"Data {i + 1}: {self.chain[i].block_data}")
            print(f"Hash {i + 1}: {self.chain[i].block_hash}\n")
    
    @property
    def last_block(self):
        return self.chain[-1]
    
    def validate_chain(self):
        """
        Valida la integridad de la blockchain verificando que cada bloque
        tenga el hash correcto del bloque anterior
        """
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i-1]
            
            # Verificar que el hash del bloque anterior coincida
            if current_block.previous_block_hash != previous_block.block_hash:
                return False
            
            # Verificar que el hash del bloque actual sea correcto
            expected_hash = hashlib.sha256(current_block.block_data.encode()).hexdigest()
            if current_block.block_hash != expected_hash:
                return False
        
        return True
    
    def get_block_by_index(self, index):
        """
        Obtiene un bloque por su índice en la cadena
        """
        if 0 <= index < len(self.chain):
            return self.chain[index]
        return None

import time

def mostrar_paso(mensaje, delay=1.5):
    """Función para mostrar mensajes con delay para simular ejecución en directo"""
    print(f"\n{'='*60}")
    print(f"🔄 {mensaje}")
    print(f"{'='*60}")
    time.sleep(delay)

def mostrar_detalle(mensaje, delay=0.8):
    """Función para mostrar detalles con delay más corto"""
    print(f"   📋 {mensaje}")
    time.sleep(delay)

def mostrar_hash(mensaje, delay=1.0):
    """Función para mostrar hashes con delay"""
    print(f"   🔐 {mensaje}")
    time.sleep(delay)

# === PASO 1: CREAR TRANSACCIONES ===
mostrar_paso("PASO 1: CREANDO TRANSACCIONES DE GEECKCOIN")
mostrar_detalle("Definiendo transacciones entre usuarios...")

t1 = "George sends 3.1 GC to Joe"
t2 = "Joe sends 2.5 GC to Adam"
t3 = "Adam sends 1.2 GC to Bob"
t4 = "Bob sends 0.5 GC to Charlie"
t5 = "Charlie sends 0.2 GC to David"
t6 = "David sends 0.1 GC to Eric"

mostrar_detalle(f"Transacción 1: {t1}")
mostrar_detalle(f"Transacción 2: {t2}")
mostrar_detalle(f"Transacción 3: {t3}")
mostrar_detalle(f"Transacción 4: {t4}")
mostrar_detalle(f"Transacción 5: {t5}")
mostrar_detalle(f"Transacción 6: {t6}")

# === PASO 2: CREAR BLOCKCHAIN ===
mostrar_paso("PASO 2: INICIALIZANDO LA BLOCKCHAIN")
mostrar_detalle("Creando nueva instancia de Blockchain...")
myblockchain = Blockchain()
mostrar_detalle("✅ Blockchain creada exitosamente")
mostrar_detalle("✅ Bloque génesis generado automáticamente")

# Mostrar el bloque génesis
mostrar_detalle("📦 Bloque Génesis:")
mostrar_detalle(f"   Datos: {myblockchain.chain[0].block_data}")
mostrar_hash(f"   Hash: {myblockchain.chain[0].block_hash}")

# === PASO 3: AGREGAR PRIMER BLOQUE ===
mostrar_paso("PASO 3: AGREGANDO PRIMER BLOQUE CON TRANSACCIONES")
mostrar_detalle("Procesando transacciones 1 y 2...")
mostrar_detalle(f"   • {t1}")
mostrar_detalle(f"   • {t2}")

mostrar_detalle("Creando nuevo bloque...")
myblockchain.create_block_from_transaction([t1, t2])
mostrar_detalle("✅ Primer bloque agregado a la cadena")

# Mostrar detalles del primer bloque
mostrar_detalle("📦 Bloque 1:")
mostrar_detalle(f"   Datos: {myblockchain.chain[1].block_data}")
mostrar_hash(f"   Hash: {myblockchain.chain[1].block_hash}")

# === PASO 4: AGREGAR SEGUNDO BLOQUE ===
mostrar_paso("PASO 4: AGREGANDO SEGUNDO BLOQUE")
mostrar_detalle("Procesando transacciones 3 y 4...")
mostrar_detalle(f"   • {t3}")
mostrar_detalle(f"   • {t4}")

mostrar_detalle("Creando nuevo bloque...")
myblockchain.create_block_from_transaction([t3, t4])
mostrar_detalle("✅ Segundo bloque agregado a la cadena")

# Mostrar detalles del segundo bloque
mostrar_detalle("📦 Bloque 2:")
mostrar_detalle(f"   Datos: {myblockchain.chain[2].block_data}")
mostrar_hash(f"   Hash: {myblockchain.chain[2].block_hash}")

# === PASO 5: AGREGAR TERCER BLOQUE ===
mostrar_paso("PASO 5: AGREGANDO TERCER BLOQUE")
mostrar_detalle("Procesando transacciones 5 y 6...")
mostrar_detalle(f"   • {t5}")
mostrar_detalle(f"   • {t6}")

mostrar_detalle("Creando nuevo bloque...")
myblockchain.create_block_from_transaction([t5, t6])
mostrar_detalle("✅ Tercer bloque agregado a la cadena")

# Mostrar detalles del tercer bloque
mostrar_detalle("📦 Bloque 3:")
mostrar_detalle(f"   Datos: {myblockchain.chain[3].block_data}")
mostrar_hash(f"   Hash: {myblockchain.chain[3].block_hash}")

# === PASO 6: MOSTRAR CADENA COMPLETA ===
mostrar_paso("PASO 6: VISUALIZANDO LA CADENA COMPLETA")
mostrar_detalle("Mostrando todos los bloques de la blockchain...")
time.sleep(1)

print(f"\n{'🔗 CADENA DE BLOQUES COMPLETA 🔗':^60}")
print("="*60)
for i in range(len(myblockchain.chain)):
    print(f"\n📦 BLOQUE {i + 1}:")
    print(f"   📋 Datos: {myblockchain.chain[i].block_data}")
    print(f"   🔐 Hash:  {myblockchain.chain[i].block_hash}")
    if i > 0:
        print(f"   🔗 Hash anterior: {myblockchain.chain[i].previous_block_hash}")
    time.sleep(1.5)

# === PASO 7: VALIDAR INTEGRIDAD ===
mostrar_paso("PASO 7: VALIDANDO LA INTEGRIDAD DE LA BLOCKCHAIN")
mostrar_detalle("Verificando que cada bloque tenga el hash correcto del bloque anterior...")
mostrar_detalle("Verificando que los hashes de los bloques sean correctos...")

is_valid = myblockchain.validate_chain()
if is_valid:
    mostrar_detalle("✅ ¡La blockchain es VÁLIDA! Todos los bloques están correctamente enlazados")
else:
    mostrar_detalle("❌ ¡ERROR! La blockchain NO es válida")

# === PASO 8: DEMOSTRAR INMUTABILIDAD ===
mostrar_paso("PASO 8: DEMOSTRANDO LA INMUTABILIDAD")
mostrar_detalle("Creando una nueva blockchain con una transacción modificada...")
mostrar_detalle("Cambiando 'George sends 3.1 GC to Joe' por 'George sends 3.2 GC to Joe'")

t1_modified = "George sends 3.2 GC to Joe"  # Cambio: 3.1 -> 3.2
mostrar_detalle("Inicializando nueva blockchain...")
myblockchain_modified = Blockchain()
mostrar_detalle("Agregando bloques con la transacción modificada...")
myblockchain_modified.create_block_from_transaction([t1_modified, t2])
myblockchain_modified.create_block_from_transaction([t3, t4])

mostrar_detalle("Comparando hashes...")
mostrar_detalle("🔍 Blockchain ORIGINAL - Hash del primer bloque:")
mostrar_hash(f"   {myblockchain.chain[1].block_hash}")

mostrar_detalle("🔍 Blockchain MODIFICADA - Hash del primer bloque:")
mostrar_hash(f"   {myblockchain_modified.chain[1].block_hash}")

hashes_diferentes = myblockchain.chain[1].block_hash != myblockchain_modified.chain[1].block_hash
mostrar_detalle(f"🔍 ¿Los hashes son diferentes? {hashes_diferentes}")

if hashes_diferentes:
    mostrar_detalle("✅ ¡PERFECTO! Un pequeño cambio en los datos genera un hash completamente diferente")
    mostrar_detalle("✅ Esto demuestra la INMUTABILIDAD de la blockchain")

# === PASO 9: ESTADÍSTICAS FINALES ===
mostrar_paso("PASO 9: ESTADÍSTICAS FINALES DE LA BLOCKCHAIN")
mostrar_detalle(f"📊 Número total de bloques: {len(myblockchain.chain)}")
mostrar_detalle(f"🔐 Hash del bloque génesis: {myblockchain.chain[0].block_hash}")
mostrar_detalle(f"🔐 Hash del último bloque: {myblockchain.last_block.block_hash}")
mostrar_detalle(f"✅ Estado de la blockchain: {'VÁLIDA' if is_valid else 'INVÁLIDA'}")

mostrar_paso("🎉 ¡BLOCKCHAIN COMPLETADA EXITOSAMENTE! 🎉")
mostrar_detalle("La blockchain GeekCoin está funcionando correctamente")
mostrar_detalle("Todas las transacciones han sido procesadas y validadas")
mostrar_detalle("La inmutabilidad ha sido demostrada")
