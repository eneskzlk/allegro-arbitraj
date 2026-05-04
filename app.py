import streamlit as st
import pandas as pd
import time

st.set_page_config(page_title="Arbitraj Link Dedektifi", layout="wide", page_icon="🔗")

st.title("🔗 Akıllı Ürün & Link Bulucu")
st.markdown("Ürün adını girin, global marketlerdeki doğrudan linkleri alın.")

# Kullanıcı Girişi
with st.container():
    urun_sorgu = st.text_input("📦 Aramak istediğiniz ürün (Örn: Oyuncak Araba)", placeholder="Ürün adını buraya yazın...")

if urun_sorgu:
    with st.spinner(f"'{urun_sorgu}' için linkler hazırlanıyor..."):
        time.sleep(1) # Simülasyon
        
        # Link Oluşturma Algoritması
        # Boşlukları sitelerin istediği formatlara (+ veya -) çeviriyoruz
        query_plus = urun_sorgu.replace(" ", "+")
        query_minus = urun_sorgu.replace(" ", "-")

        links = {
            "AliExpress": f"https://www.aliexpress.com/wholesale?SearchText={query_plus}",
            "Allegro (Polonya)": f"https://allegro.pl/listing?string={query_plus}",
            "Amazon.de": f"https://www.amazon.de/s?k={query_plus}",
            "Trendyol (TR)": f"https://www.trendyol.com/sr?q={query_plus}"
        }

        # Sonuç Paneli
        st.subheader(f"📍 {urun_sorgu} İçin Hızlı Erişim Noktaları")
        
        # Kartlar halinde linkler
        cols = st.columns(len(links))
        for i, (site, link) in enumerate(links.items()):
            with cols[i]:
                st.info(f"**{site}**")
                st.markdown(f"[Ürünleri Gör (Tıkla)]({link})")
                # Alternatif olarak şık bir buton:
                st.link_button(f"{site}'da Ara", link, use_container_width=True)

        st.divider()

        # Karlılık Tahmin Paneli (Otomatik doldurma simülasyonu)
        st.header("💰 Tahmini Analiz")
        
        c1, c2, c3 = st.columns(3)
        with c1:
            ali_fiyat = st.number_input("AliExpress Tahmini ($)", value=8.50)
        with c2:
            allegro_fiyat = st.number_input("Allegro Tahmini (PLN -> $)", value=25.0)
        with c3:
            st.metric("Potansiyel Fark", f"{allegro_fiyat - ali_fiyat:.2f} $")

        st.success(f"💡 İpucu: Yukarıdaki butonlara basarak her sitedeki en ucuz '{urun_sorgu}' modelini manuel kontrol edip fiyatları güncelleyebilirsin.")

else:
    st.info("Ürün adını yazarak başlayın. Sistem size otomatik olarak pazar yeri linklerini sunacaktır.")