import streamlit as st
import psycopg2
import psycopg2.extras

# 1. Conexión centralizada a tu PostgreSQL en Docker
def obtener_conexion():
    return psycopg2.connect(
        host="127.0.0.1",
        database="academia_db",  # Reemplaza con el nombre real de tu BD
        user="user_ana",         # Reemplaza con tu usuario
        password="pass123"    # Reemplaza con tu contraseña
    )

st.set_page_config(page_title="Control de Notas e Informática", layout="wide")
st.title("🎓 Sistema de Control de Notas y Zona Académica")
st.markdown("---")

# ==========================================
# SECCIÓN 1: REGISTROS (ESTUDIANTES Y TAREAS)
# ==========================================
col1, col2 = st.columns(2)

with col1:
    st.subheader("👤 Registrar Nuevo Estudiante")
    nuevo_estudiante = st.text_input("Nombre completo del estudiante:")
    if st.button("Guardar Estudiante"):
        if nuevo_estudiante:
            conn = obtener_conexion()
            cur = conn.cursor()
            cur.execute("INSERT INTO estudiantes (nombre) VALUES (%s);", (nuevo_estudiante,))
            conn.commit()
            cur.close()
            conn.close()
            st.success(f"Estudiante '{nuevo_estudiante}' registrado con éxito.")
            st.rerun()
        else:
            st.warning("Por favor, ingresa un nombre válido.")

with col2:
    st.subheader("📝 Crear Nueva Tarea")
    titulo_tarea = st.text_input("Título de la tarea o actividad:")
    puntos_tarea = st.number_input("Valor de la tarea (Puntos):", min_value=1, max_value=100, value=15)
    if st.button("Crear Tarea"):
        if titulo_tarea:
            conn = obtener_conexion()
            cur = conn.cursor()
            cur.execute("INSERT INTO tareas (titulo, puntos_maximos) VALUES (%s, %s);", (titulo_tarea, puntos_tarea))
            conn.commit()
            cur.close()
            conn.close()
            st.success(f"Tarea '{titulo_tarea}' de {puntos_tarea} pts creada.")
            st.rerun()
        else:
            st.warning("Por favor, ingresa un título para la tarea.")

st.markdown("---")

# ==========================================
# SECCIÓN 2: ASIGNACIÓN DE NOTAS (FORMULARIO)
# ==========================================
st.subheader("✍️ Asignar Calificaciones")

# Extraer estudiantes y tareas actuales para los desplegables
conn = obtener_conexion()
cur = conn.cursor(cursor_factory=psycopg2.extras.DictCursor)

cur.execute("SELECT id, nombre FROM estudiantes ORDER BY nombre;")
lista_estudiantes = cur.fetchall()

cur.execute("SELECT id, titulo, puntos_maximos FROM tareas ORDER BY id;")
cur.execute("SELECT id_estudiante AS id, nombre FROM estudiantes ORDER BY nombre;")
cur.close()
cur.execute("SELECT id_tarea AS id, titulo, puntos_maximos FROM tareas ORDER BY id_tarea;")
# Validar que existan datos antes de mostrar el formulario
if lista_estudiantes and lista_tareas:
    # Mapear datos para los selectbox
    dict_estudiantes = {est["nombre"]: est["id"] for est in lista_estudiantes}
    dict_tareas = {f"{t['titulo']} ({t['puntos_maximos']} pts)": (t["id"], t["puntos_maximos"]) for t in lista_tareas}
    
    col_form1, col_form2, col_form3 = st.columns(3)
    
    with col_form1:
        estudiante_seleccionado = st.selectbox("Selecciona al estudiante:", list(dict_estudiantes.keys()))
    with col_form2:
        tarea_seleccionada = st.selectbox("Selecciona la tarea:", list(dict_tareas.keys()))
    with col_form3:
        id_tarea, max_pts = dict_tareas[tarea_seleccionada]
        nota_asignada = st.number_input("Nota obtenida:", min_value=0, max_value=max_pts, value=0)
        
    if st.button("Asignar Nota"):
        id_estudiante = dict_estudiantes[estudiante_seleccionado]
        conn = obtener_conexion()
        cur = conn.cursor()
        try:
            # UPSERT: Si ya tiene nota en esa tarea, la actualiza; si no, la inserta
            cur.execute("""
                INSERT INTO notas (estudiante_id, tarea_id, puntos_obtenidos) 
                VALUES (%s, %s, %s)
                ON CONFLICT (estudiante_id, tarea_id) 
                DO UPDATE SET puntos_obtenidos = EXCLUDED.puntos_obtenidos;
            """, (id_estudiante, id_tarea, nota_asignada))
            conn.commit()
            st.success(f"Nota de {nota_asignada} pts asignada a {estudiante_seleccionado}.")
            st.rerun()
        except Exception as e:
            st.error(f"Error en la base de datos: {e}")
        finally:
            cur.close()
            conn.close()
else:
    st.info("💡 Registra al menos un estudiante y una tarea para habilitar el formulario de notas.")

st.markdown("---")

# ==========================================
# SECCIÓN 3: REPORTE DE ZONA ACUMULADA (SUMATORIA)
# ==========================================
st.subheader("📊 Reporte de Rendimiento y Zona Acumulada")

conn = obtener_conexion()
cur = conn.cursor(cursor_factory=psycopg2.extras.DictCursor)

# Query con agregación SQL (SUM) para calcular la zona acumulada de cada alumno
query_reporte = """
    SELECT 
        e.nombre AS estudiante,
        COALESCE(SUM(n.puntos_obtenidos), 0) AS zona_acumulada
    FROM estudiantes e
    LEFT JOIN notas n ON e.id = n.estudiante_id
    GROUP BY e.id, e.nombre
    ORDER BY zona_acumulada DESC;
"""
cur.execute(query_reporte)
reporte_data = cur.fetchall()
cur.close()
conn.close()

if reporte_data:
    # Mostrar los datos en tarjetas visuales limpias o tabla
    for fila in reporte_data:
        est = fila["estudiante"]
        zona = fila["zona_acumulada"]
        
        # Formatear la salida tal como la pediste: nota/100
        st.markdown(f"🔹 **{est}** — Zona Actual: `{zona}/100`")
        st.progress(min(int(zona), 100)) # Barra de progreso visual
else:
    st.info("No hay datos de rendimiento disponibles en este momento.")