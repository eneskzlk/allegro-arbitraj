import streamlit as st
import random

# Sayfa Yapılandırması
st.set_page_config(page_title="Arbitraj Global Pro", layout="wide", page_icon="🌎")

# --- GERÇEKÇİ FİYAT VERİ TABANI ---
market_data = {
    "saat": {"ali": 15.0, "pl": 45.0}, "watch": {"ali": 15.0, "pl": 45.0}, "zegarek": {"ali": 15.0, "pl": 45.0},
    "kulaklık": {"ali": 12.0, "pl": 35.0}, "headphone": {"ali": 12.0, "pl": 35.0}, "sluchawki": {"ali": 12.0, "pl": 35.0},
    "araba": {"ali": 8.0, "pl": 22.0}, "car": {"ali": 8.0, "pl": 22.0}, "samochod": {"ali": 8.0, "pl": 22.0},
    "telefon": {"ali": 150.0, "pl": 400.0}, "phone": {"ali": 150.0, "pl": 400.0},
    "oyuncak": {"ali": 10.0, "pl": 28.0}, "toy": {"ali": 10.0, "pl": 28.0}, "zabawka": {"ali": 10.0, "pl": 28.0},
    "mouse": {"ali": 7.0, "pl": 18.0}, "klavye": {"ali": 20.0, "pl": 55.0}
}

def gercekci_fiyat_tahmini(urun_adi):
    urun_adi = urun_adi.lower()
    for key in market_data:
        if key in urun_adi:
            return market_data[key]["ali"], market_data[key]["pl"]
    return 10.0, 25.0

# --- DİL VE ÜLKE ÖZEL AYARLARI ---
languages = {
    "Türkçe": {
        "title": "🌎 Arbitraj Global Analiz",
        "search_label": "Ürün Adını Girin",
        "search_placeholder": "Örn: Oyuncak Saat",
        "market_links": "📍 Pazar Yeri Linkleri",
        "analysis_header": "⚖️ Maliyet ve Kâr Hesaplayıcı",
        "cost_header": "📥 Alış (Maliyet)",
        "price_label": "Birim Fiyat ($)",
        "shipping_label": "Kargo Ücreti ($)",
        "tax_label": "Türkiye Gümrük Vergisi (%)",
        "tax_default": 30,
        "total_cost": "Toplam Maliyet",
        "sell_header": "📤 Satış (Hedef)",
        "sell_price": "Satış Fiyatı ($)",
        "commission": "Komisyon (%)",
        "net_income": "Net Gelir",
        "profit_header": "💰 Net Kazanç",
        "profit_label": "Birim Başı Kâr",
        "success_msg": "✅ Kârlı Ürün!",
        "error_msg": "❌ Zarar Riski!",
        "info_msg": "Aramaya başlamak için bir ürün adı yazın."
    },
    "Polski": {
        "title": "🌎 Arbitraż Globalny Analiza",
        "search_label": "Wpisz nazwę produktu",
        "search_placeholder": "np. Zegarek",
        "market_links": "📍 Linki do Rynków",
        "analysis_header": "⚖️ Kalkulator Kosztów i Zysków",
        "cost_header": "📥 Zakup (Koszt)",
        "price_label": "Cena jednostkowa ($)",
        "shipping_label": "Koszt wysyłki ($)",
        "tax_label": "Podatek Cło/VAT PL (%)",
        "tax_default": 23,
        "total_cost": "Całkowity koszt",
        "sell_header": "📤 Sprzedaż (Cel)",
        "sell_price": "Cena sprzedaży ($)",
        "commission": "Prowizja (%)",
        "net_income": "Przychód netto",
        "profit_header": "💰 Zysk netto",
        "profit_label": "Zysk na jednostkę",
        "success_msg": "✅ Produkt zyskowny!",
        "error_msg": "❌ Ryzyko straty!",
        "info_msg": "Wpisz nazwę produktu, aby rozpocząć."
    },
    "English": {
        "title": "🌎 Global Arbitrage Analysis",
        "search_label": "Enter Product Name",
        "search_placeholder": "e.g. Smart Watch",
        "market_links": "📍 Marketplace Links",
        "analysis_header": "⚖️ Cost and Profit Calculator",
        "cost_header": "📥 Purchase (Cost)",
        "price_label": "Unit Price ($)",
        "shipping_label": "Shipping Fee ($)",
        "tax_label": "Global Customs Tax (%)",
        "tax_default": 15,
        "total_cost": "Total Cost",
        "sell_header": "📤 Selling (Target)",
        "sell_price": "Selling Price ($)",
        "commission": "Commission (%)",
        "net_income": "Net Income",
        "profit_header": "💰 Net Profit",
        "profit_label": "Profit per Unit",
        "success_msg": "✅ Profitable Item!",
        "error_msg": "❌ Risk of Loss!",
        "info_msg": "Type a product name to start."
    }
}

# --- YAN PANEL ---
with st.sidebar:
    st.header("⚙️ Settings / Ayarlar")
    lang_choice = st.selectbox("Language / Dil / Język", ["Türkçe", "Polski", "English"])
    L = languages[lang_choice]

# --- ANA SAYFA ---
st.title(L["title"])
urun = st.text_input(L["search_label"], placeholder=L["search_placeholder"])

if urun:
    # --- LİNK HAZIRLAMA (Amazon Düzeltilmiş) ---
    q = urun.replace(" ", "+")
    tahmini_alis, tahmini_satis = gercekci_fiyat_tahmini(urun)

    amazon_tr = f"https://www.amazon.com.tr/s?k={q}"
    amazon_pl = f"https://www.amazon.pl/s?k={q}"
    amazon_de = f"https://www.amazon.de/s?k={q}"
    trendyol = f"https://www.trendyol.com/sr?q={q}"
    allegro = f"https://allegro.pl/listing?string={q}"
    aliexpress = f"https://www.aliexpress.com/wholesale?SearchText={q}"

    # MARKET LİNKLERİ
    st.subheader(L["market_links"])
    c_l1 = st.columns(3)
    c_l2 = st.columns(3)
    
    c_l1[0].link_button("AliExpress", aliexpress, use_container_width=True)
    c_l1[1].link_button("Allegro PL", allegro, use_container_width=True)
    c_l1[2].link_button("Trendyol TR", trendyol, use_container_width=True)
    
    c_l2[0].link_button("Amazon TR", amazon_tr, use_container_width=True)
    c_l2[1].link_button("Amazon PL", amazon_pl, use_container_width=True)
    c_l2[2].link_button("Amazon DE", amazon_de, use_container_width=True)

    st.divider()

    # HESAPLAMA ALANI
    st.header(L["analysis_header"])
    c1, c2, c3 = st.columns(3)

    with c1:
        st.subheader(L["cost_header"])
        alis_fiyati = st.number_input(L["price_label"], value=tahmini_alis)
        kargo = st.number_input(L["shipping_label"], value=5.0)
        vergi = st.slider(L["tax_label"], 0, 100, L["tax_default"])
        
        toplam_maliyet = alis_fiyati + kargo + (alis_fiyati * vergi / 100)
        st.info(f"**{L['total_cost']}: {toplam_maliyet:.2f} $**")

    with c2:
        st.subheader(L["sell_header"])
        s_fiyat = st.number_input(L["sell_price"], value=tahmini_satis)
        komisyon = st.slider(L["commission"], 0, 25, 12)
        net_gelir = s_fiyat * (1 - komisyon/100)
        st.warning(f"**{L['net_income']}: {net_gelir:.2f} $**")

    with c3:
        st.subheader(L["profit_header"])
        net_kar = net_gelir - toplam_maliyet
        roi = (net_kar / toplam_maliyet) * 100 if toplam_maliyet > 0 else 0
        st.metric(L["profit_label"], f"{net_kar:.2f} $", delta=f"%{roi:.1f} ROI")

        if net_kar > 0:
            st.success(L["success_msg"])
            st.balloons()
        else:
            st.error(L["error_msg"])
else:
    st.info(L["info_msg"])
