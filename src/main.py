import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# --- 1. Preparazione dei Dati ---

# Definizione dei valori dell'asse X e delle serie di dati
k_values = [0, 10, 50, 100, 500, 1000, 5000, 10000, 1000000]

raw_data = {
    'k': k_values,
    'ID (uint64_t)': ['2.064', '1.788', '2.734', '4.158', '13.550', '26.090', '200.072', '387.428', 'N/D'],
    'FIELD1 (float)': ['6.521', '6.142', '7.021', '8.299', '19.385', '33.396', '144.391', '278.642', 'N/D'],
    'FIELD2 (int64_t)': ['6.468', '6.030', '7.245', '8.457', '19.290', '33.208', '144.689', '283.262', 'N/D'],
    'FIELD3 (stringa)': ['7.518', '7.041', '8.200', '10.349', '27.168', '48.935', '216.612', '434.768', 'N/D']
}

# Creazione del DataFrame pandas
df = pd.DataFrame(raw_data)

# Pulizia dei dati: Sostituzione di "N/D" con NaN (Not a Number) di numpy
# e conversione delle colonne stringa in formati numerici (float).
# Matplotlib interromperà automaticamente la linea dove incontra NaN.
cols_to_convert = ['ID (uint64_t)', 'FIELD1 (float)', 'FIELD2 (int64_t)', 'FIELD3 (stringa)']
for col in cols_to_convert:
    df[col] = df[col].replace('N/D', np.nan)
    df[col] = pd.to_numeric(df[col])
# --- 2. Configurazione del Grafico ---

# Impostazione dello stile per un look pulito e professionale
try:
    plt.style.use('seaborn-v0_8-whitegrid')
except OSError:
    # Fallback se lo stile specifico non è disponibile
    plt.style.use('ggplot')

# Creazione della figura e degli assi con alta risoluzione (DPI) per qualità di stampa
fig, ax = plt.subplots(figsize=(7, 4.2), dpi=200)

# Definizione di stili distinti per ogni serie (colore e marcatore)
# Uso colori ad alto contrasto e marcatori chiari.
styles = [
    {'col': 'ID (uint64_t)', 'color': '#0072B2', 'marker': 'o', 'label': 'ID (uint64_t)'},      # Blu, Cerchio
    {'col': 'FIELD1 (float)', 'color': '#D55E00', 'marker': 's', 'label': 'FIELD1 (float)'},    # Arancione, Quadrato
    {'col': 'FIELD2 (int64_t)', 'color': '#009E73', 'marker': '^', 'label': 'FIELD2 (int64_t)'}, # Verde acqua, Triangolo su
    {'col': 'FIELD3 (stringa)', 'color': '#CC79A7', 'marker': 'D', 'label': 'FIELD3 (stringa)'}  # Rosa antico, Diamante
]

# --- 3. Tracciamento delle Linee ---

# Dato che i valori di K sono non lineari e includono 0 (problematico per scale log),
# usiamo posizioni equidistanti sull'asse X e etichettiamo manualmente i tick.
x_positions = np.arange(len(df['k']))

for style in styles:
    ax.plot(x_positions, 
            df[style['col']], 
            label=style['label'],
            color=style['color'],
            marker=style['marker'],
            markersize=1,     # Dimensione del marcatore
            linewidth=0.4,      # Spessore della linea
            linestyle='-',    # Linea solida
            alpha=0.9         # Leggera trasparenza
           )

# --- 4. Personalizzazione degli Assi e della Legenda ---

# Configurazione Asse X (usando le posizioni discrete e le etichette originali di k)
ax.set_xticks(x_positions)
ax.set_xticklabels(df['k'].astype(str), fontsize=10)
ax.set_xlabel("Valore di k (Soglia Ibrida)", fontsize=11, fontweight='bold', labelpad=10)

# Configurazione Asse Y
ax.set_ylabel("Tempo di Esecuzione (secondi)", fontsize=11, fontweight='bold', labelpad=10)
# Aggiungo un po' di margine superiore per evitare che i punti più alti tocchino il bordo
ax.set_ylim(bottom=0, top=df[cols_to_convert].max().max() * 1.1) 

# Titolo (opzionale ma raccomandato per professionalità)
ax.set_title("Analisi Prestazioni Algoritmo Ibrido (Selection Sort + Quick Sort)", fontsize=13, pad=15)

# Griglia
ax.grid(True, which='major', linestyle='--', linewidth=0.6, color='gray', alpha=0.5)

# Configurazione della Legenda
# Posizionata orizzontalmente in basso, fuori dall'area del grafico.
legend = ax.legend(loc='upper center', 
                   bbox_to_anchor=(0.5, -0.18), # Sposta la legenda sotto l'asse X
                   ncol=4,                      # 4 colonne per disposizione orizzontale
                   fontsize='small',            # Font ridotto come richiesto
                   frameon=True, 
                   fancybox=True, 
                   shadow=True)

# --- 5. Finalizzazione e Salvataggio ---

# Aggiusta il layout per assicurarsi che nulla venga tagliato (specialmente la legenda esterna)
plt.tight_layout()
# Aggiunge spazio extra in fondo per la legenda
plt.subplots_adjust(bottom=0.22)

# Salvataggio dell'immagine ad alta risoluzione
output_filename = 'grafico_performance_ibrido.png'
plt.savefig(output_filename, dpi=200, bbox_inches='tight')
print(f"Grafico salvato come '{output_filename}'")

# Mostra il grafico a video (se l'ambiente lo supporta)
plt.show()