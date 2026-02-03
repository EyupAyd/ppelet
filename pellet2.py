# -*- coding: utf-8 -*-
"""
Created on Tue Feb  3 14:04:38 2026

@author: 5
"""

import streamlit as st
import math
import matplotlib.pyplot as plt

# Sayfa Ayarları
st.set_page_config(page_title="Palet Optimizasyon Pro", layout="wide")
st.title("📦 Bobin Palet Yerleşim Simülasyonu")

# Yan Menü (Inputlar)
with st.sidebar:
    st.header("📏 Ölçü Parametreleri")
    b_cap = st.number_input("Bobin Çapı (cm):", value=25.0)
    p_en = st.number_input("Palet Eni (cm):", value=113.0)
    p_boy = st.number_input("Palet Boyu (cm):", value=113.0)
    t_payi = st.number_input("İzin Verilen Taşma (cm):", value=2.0)
    kat_sayisi = st.number_input("Toplam Kat Sayısı:", value=8)

# Hesaplama Mantığı
eff_en = p_en + t_payi
eff_boy = p_boy + t_payi

# 1. Standart (Grid) Dizilim
r_grid = math.floor(eff_en / b_cap)
c_grid = math.floor(eff_boy / b_cap)
toplam_grid = r_grid * c_grid

# 2. Arı Kovanı (Staggered) Dizilim
h = b_cap * math.sqrt(3) / 2  # Satırlar arası dikey mesafe
n_rows = math.floor((eff_boy - b_cap) / h) + 1

r1 = math.floor(eff_en / b_cap) # 1. satır adedi
r2 = math.floor((eff_en - b_cap/2) / b_cap) # 2. satır (kaymış olan) adedi

n_r1 = math.ceil(n_rows / 2)
n_r2 = math.floor(n_rows / 2)
toplam_staggered = (n_r1 * r1) + (n_r2 * r2)

# Sonuçları Göster
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Tek Kat (Arı Kovanı)", f"{toplam_staggered} Adet")
with col2:
    st.metric("Toplam (8 Kat)", f"{toplam_staggered * kat_sayisi} Adet")
with col3:
    st.metric("Dizilim Tipi", "Arı Kovanı (4-4-4-4-4)" if toplam_staggered == 20 else "Standart")

# --- GÖRSEL ŞEMA ÇİZİMİ ---
st.write("---")
st.subheader("🖼️ Kuş Bakışı Yerleşim Planı")

fig, ax = plt.subplots(figsize=(10, 10))
ax.set_xlim(-5, eff_en + 5)
ax.set_ylim(-5, eff_boy + 5)
ax.set_aspect('equal')

# Palet Çizimi
palet = plt.Rectangle((0, 0), p_en, p_boy, color='#8B4513', fill=False, linewidth=3, label='Palet')
ax.add_patch(palet)

# Taşma Sınırı (Kesik Çizgi)
tasma = plt.Rectangle((-t_payi/2, -t_payi/2), eff_en, eff_boy, color='red', fill=False, linestyle='--', alpha=0.3)
ax.add_patch(tasma)

# Bobinleri Çiz
for r in range(int(n_rows)):
    current_cols = r1 if r % 2 == 0 else r2
    x_offset = (b_cap / 2) if r % 2 != 0 else 0
    
    for c in range(int(current_cols)):
        cx = x_offset + (c * b_cap) + (b_cap / 2)
        cy = (r * h) + (b_cap / 2)
        
        # Bobin Dairesi
        circle = plt.Circle((cx, cy), b_cap / 2, color='#3498db', alpha=0.7, edgecolor='white', linewidth=1)
        ax.add_patch(circle)
        # Numara Yaz
        ax.text(cx, cy, f"{c+1}", color='white', ha='center', va='center', fontsize=9, fontweight='bold')

plt.axis('off')
st.pyplot(fig)

st.info(f"Not: Bu şema {t_payi} cm taşma payı dahil edilerek hesaplanmıştır.")