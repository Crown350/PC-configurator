from __future__ import annotations

from pathlib import Path
from app.models import db, User, Component, ReadyBuild, ReadyBuildItem

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / 'static' / 'images'
COMPONENTS_DIR = STATIC_DIR / 'components'
BUILDS_DIR = STATIC_DIR / 'builds'

PRODUCTS = {
    "cpu": [
        {
            "name": "AMD Athlon 200GE",
            "file": "amd_athlon_200ge.webp"
        },
        {
            "name": "AMD Athlon 3000G",
            "file": "amd_athlon_3000g.webp"
        },
        {
            "name": "AMD Ryzen 3 3100",
            "file": "amd_ryzen_3_3100.webp"
        },
        {
            "name": "AMD Ryzen 3 4100",
            "file": "amd_ryzen_3_4100.webp"
        },
        {
            "name": "AMD Ryzen 5 3400G",
            "file": "amd_ryzen_5_3400g.webp"
        },
        {
            "name": "AMD Ryzen 5 3600",
            "file": "amd_ryzen_5_3600.webp"
        },
        {
            "name": "AMD Ryzen 5 4500",
            "file": "amd_ryzen_5_4500.webp"
        },
        {
            "name": "AMD Ryzen 5 4600G",
            "file": "amd_ryzen_5_4600g.webp"
        },
        {
            "name": "AMD Ryzen 5 5500",
            "file": "amd_ryzen_5_5500.webp"
        },
        {
            "name": "AMD Ryzen 5 5600X",
            "file": "amd_ryzen_5_5600x.webp"
        },
        {
            "name": "AMD Ryzen 5 7600",
            "file": "amd_ryzen_5_7600.webp"
        },
        {
            "name": "AMD Ryzen 5 7600X",
            "file": "amd_ryzen_5_7600x.webp"
        },
        {
            "name": "AMD Ryzen 7 3700X",
            "file": "amd_ryzen_7_3700x.webp"
        },
        {
            "name": "AMD Ryzen 7 5700G",
            "file": "amd_ryzen_7_5700g.webp"
        },
        {
            "name": "AMD Ryzen 7 5800X",
            "file": "amd_ryzen_7_5800x.webp"
        },
        {
            "name": "AMD Ryzen 7 7700X",
            "file": "amd_ryzen_7_7700x.webp"
        },
        {
            "name": "AMD Ryzen 7 7800X3D",
            "file": "amd_ryzen_7_7800x3d.webp"
        },
        {
            "name": "AMD Ryzen 9 3900X",
            "file": "amd_ryzen_9_3900x.webp"
        },
        {
            "name": "AMD Ryzen 9 5900X",
            "file": "amd_ryzen_9_5900x.webp"
        },
        {
            "name": "AMD Ryzen 9 7900X",
            "file": "amd_ryzen_9_7900x.webp"
        },
        {
            "name": "AMD Ryzen 9 7950X",
            "file": "amd_ryzen_9_7950x.webp"
        },
        {
            "name": "AMD Ryzen 9 7950X3D",
            "file": "amd_ryzen_9_7950x3d.webp"
        },
        {
            "name": "Intel Celeron G5900",
            "file": "intel_celeron_g5900.webp"
        },
        {
            "name": "Intel Celeron G6900",
            "file": "intel_celeron_g6900.webp"
        },
        {
            "name": "Intel Core i3-10105",
            "file": "intel_core_i3_10105.webp"
        },
        {
            "name": "Intel Core i5-10400F",
            "file": "intel_core_i5_10400f.jpg"
        },
        {
            "name": "Intel Core i5-10600K",
            "file": "intel_core_i5_10600k.webp"
        },
        {
            "name": "Intel Core i5-11400F",
            "file": "intel_core_i5_11400f.webp"
        },
        {
            "name": "Intel Core i5-12400F",
            "file": "intel_core_i5_12400f.jpg"
        },
        {
            "name": "Intel Core i5-12600KF",
            "file": "intel_core_i5_12600kf.webp"
        },
        {
            "name": "Intel Core i5-13400F",
            "file": "intel_core_i5_13400f.jpg"
        },
        {
            "name": "Intel Core i5-13600K",
            "file": "intel_core_i5_13600k.webp"
        },
        {
            "name": "Intel Core i7-10700F",
            "file": "intel_core_i7_10700f.webp"
        },
        {
            "name": "Intel Core i7-11700F",
            "file": "intel_core_i7_11700f.webp"
        },
        {
            "name": "Intel Core i7-12700F",
            "file": "intel_core_i7_12700f.webp"
        },
        {
            "name": "Intel Core i7-13700K",
            "file": "intel_core_i7_13700k.webp"
        },
        {
            "name": "Intel Core i7-13700KF",
            "file": "intel_core_i7_13700kf.webp"
        },
        {
            "name": "Intel Core i7-9700K",
            "file": "intel_core_i7_9700k.webp"
        },
        {
            "name": "Intel Core i9-10900K",
            "file": "intel_core_i9_10900k.webp"
        },
        {
            "name": "Intel Core i9-11900K",
            "file": "intel_core_i9_11900k.webp"
        },
        {
            "name": "Intel Core i9-12900K",
            "file": "intel_core_i9_12900k.webp"
        },
        {
            "name": "Intel Core i9-13900K",
            "file": "intel_core_i9_13900k.webp"
        },
        {
            "name": "Intel Core i9-13900KF",
            "file": "intel_core_i9_13900kf.webp"
        },
        {
            "name": "Intel Core i9-9900K",
            "file": "intel_core_i9_9900k.webp"
        },
        {
            "name": "Intel Pentium G6400",
            "file": "intel_pentium_g6400.webp"
        },
        {
            "name": "Intel Pentium Gold G7400",
            "file": "intel_pentium_gold_g7400.webp"
        },
        {
            "name": "Intel Core i3-10100F",
            "file": "intel_core_i3_10100f.jpg"
        },
        {
            "name": "Intel Core i3-12100F",
            "file": "intel_core_i3_12100f.jpg"
        },
        {
            "name": "Intel Core i3-13100F",
            "file": "intel_core_i3_13100f.jpg"
        }
    ],
    "gpu": [
        {
            "name": "GTX 1050 Ti",
            "file": "gtx_1050_ti.webp"
        },
        {
            "name": "GTX 1060",
            "file": "gtx_1060.webp"
        },
        {
            "name": "GTX 1070",
            "file": "gtx_1070.webp"
        },
        {
            "name": "GTX 1080 Ti",
            "file": "gtx_1080_ti.webp"
        },
        {
            "name": "GTX 1080",
            "file": "gtx_1080.webp"
        },
        {
            "name": "GTX 1650",
            "file": "gtx_1650.webp"
        },
        {
            "name": "GTX 1660 Super",
            "file": "gtx_1660_super.webp"
        },
        {
            "name": "GTX 1660 Ti",
            "file": "gtx_1660_ti.webp"
        },
        {
            "name": "GTX 1660",
            "file": "gtx_1660.webp"
        },
        {
            "name": "RTX 3050",
            "file": "rtx_3050.webp"
        },
        {
            "name": "RTX 3060 Ti",
            "file": "rtx_3060_ti.webp"
        },
        {
            "name": "RTX 3060",
            "file": "rtx_3060.webp"
        },
        {
            "name": "RTX 3070 Ti",
            "file": "rtx_3070_ti.webp"
        },
        {
            "name": "RTX 3070",
            "file": "rtx_3070.webp"
        },
        {
            "name": "RTX 3080 Ti",
            "file": "rtx_3080_ti.webp"
        },
        {
            "name": "RTX 3080",
            "file": "rtx_3080.webp"
        },
        {
            "name": "RTX 3090 Ti",
            "file": "rtx_3090_ti.webp"
        },
        {
            "name": "RTX 3090",
            "file": "rtx_3090.webp"
        },
        {
            "name": "RTX 4060 Ti",
            "file": "rtx_4060_ti.webp"
        },
        {
            "name": "RTX 4060",
            "file": "rtx_4060.webp"
        },
        {
            "name": "RTX 4070 Super",
            "file": "rtx_4070_super.webp"
        },
        {
            "name": "RTX 4070 Ti",
            "file": "rtx_4070_ti.webp"
        },
        {
            "name": "RTX 4070",
            "file": "rtx_4070.webp"
        },
        {
            "name": "RTX 4080",
            "file": "rtx_4080.webp"
        },
        {
            "name": "RTX 4090",
            "file": "rtx_4090.webp"
        },
        {
            "name": "RX 550",
            "file": "rx_550.webp"
        },
        {
            "name": "RX 5500 XT",
            "file": "rx_5500_xt.webp"
        },
        {
            "name": "RX 560",
            "file": "rx_560.webp"
        },
        {
            "name": "RX 5600 XT",
            "file": "rx_5600_xt.webp"
        },
        {
            "name": "RX 570",
            "file": "rx_570.webp"
        },
        {
            "name": "RX 5700 XT",
            "file": "rx_5700_xt.webp"
        },
        {
            "name": "RX 580",
            "file": "rx_580.webp"
        },
        {
            "name": "RX 590",
            "file": "rx_590.webp"
        },
        {
            "name": "RX 6500 XT",
            "file": "rx_6500_xt.webp"
        },
        {
            "name": "RX 6600 XT",
            "file": "rx_6600_xt.webp"
        },
        {
            "name": "RX 6600",
            "file": "rx_6600.webp"
        },
        {
            "name": "RX 6650 XT",
            "file": "rx_6650_xt.webp"
        },
        {
            "name": "RX 6700 XT",
            "file": "rx_6700_xt.webp"
        },
        {
            "name": "RX 6750 XT",
            "file": "rx_6750_xt.webp"
        },
        {
            "name": "RX 6800 XT",
            "file": "rx_6800_xt.webp"
        },
        {
            "name": "RX 6800",
            "file": "rx_6800.webp"
        },
        {
            "name": "RX 6900 XT",
            "file": "rx_6900_xt.webp"
        },
        {
            "name": "RX 6950 XT",
            "file": "rx_6950_xt.webp"
        },
        {
            "name": "RX 7600",
            "file": "rx_7600.webp"
        },
        {
            "name": "RX 7700 XT",
            "file": "rx_7700_xt.webp"
        },
        {
            "name": "RX 7800 XT",
            "file": "rx_7800_xt.webp"
        },
        {
            "name": "RX 7900 XT",
            "file": "rx_7900_xt.webp"
        },
        {
            "name": "RX 7900 XTX",
            "file": "rx_7900_xtx.webp"
        }
    ],
    "motherboard": [
        {
            "name": "ASRock B450M PRO4",
            "file": "asrock_b450m_pro4.webp"
        },
        {
            "name": "ASRock B550 Steel Legend",
            "file": "asrock_b550_steel_legend.webp"
        },
        {
            "name": "ASRock B550M PRO4",
            "file": "asrock_b550m_pro4.webp"
        },
        {
            "name": "ASRock B660 Steel Legend",
            "file": "asrock_b660_steel_legend.webp"
        },
        {
            "name": "ASRock B660M PRO RS",
            "file": "asrock_b660m_pro_rs.webp"
        },
        {
            "name": "ASRock B760 PRO RS",
            "file": "asrock_b760_pro_rs.webp"
        },
        {
            "name": "ASRock H610M-HDV",
            "file": "asrock_h610m_hdv.webp"
        },
        {
            "name": "ASRock X570 Steel Legend",
            "file": "asrock_x570_steel_legend.webp"
        },
        {
            "name": "ASRock X670E PRO RS",
            "file": "asrock_x670e_pro_rs.webp"
        },
        {
            "name": "ASRock Z690 Phantom Gaming 4",
            "file": "asrock_z690_phantom_gaming_4.webp"
        },
        {
            "name": "ASRock Z790 PRO RS",
            "file": "asrock_z790_pro_rs.webp"
        },
        {
            "name": "ASUS PRIME B450M-K",
            "file": "asus_prime_b450m_k.webp"
        },
        {
            "name": "ASUS PRIME B550M-K",
            "file": "asus_prime_b550m_k.webp"
        },
        {
            "name": "ASUS PRIME B660M-K",
            "file": "asus_prime_b660m_k.webp"
        },
        {
            "name": "ASUS PRIME H610M-K",
            "file": "asus_prime_h610m_k.webp"
        },
        {
            "name": "ASUS PRIME X670-P",
            "file": "asus_prime_x670_p.webp"
        },
        {
            "name": "ASUS PRIME Z790-P",
            "file": "asus_prime_z790_p.webp"
        },
        {
            "name": "ASUS ROG MAXIMUS Z690 HERO",
            "file": "asus_rog_maximus_z690_hero.webp"
        },
        {
            "name": "ASUS ROG STRIX B550-F",
            "file": "asus_rog_strix_b550_f.webp"
        },
        {
            "name": "ASUS ROG STRIX B760-F",
            "file": "asus_rog_strix_b760_f.webp"
        },
        {
            "name": "ASUS ROG STRIX X570-E",
            "file": "asus_rog_strix_x570_e.webp"
        },
        {
            "name": "ASUS ROG STRIX X670E-E",
            "file": "asus_rog_strix_x670e_e.webp"
        },
        {
            "name": "ASUS TUF B550-PLUS",
            "file": "asus_tuf_b550_plus.webp"
        },
        {
            "name": "ASUS TUF B660-PLUS",
            "file": "asus_tuf_b660_plus.webp"
        },
        {
            "name": "Gigabyte B450M DS3H",
            "file": "gigabyte_b450m_ds3h.webp"
        },
        {
            "name": "Gigabyte B550 AORUS ELITE",
            "file": "gigabyte_b550_aorus_elite.webp"
        },
        {
            "name": "Gigabyte B550M DS3H",
            "file": "gigabyte_b550m_ds3h.webp"
        },
        {
            "name": "Gigabyte B660 AORUS PRO",
            "file": "gigabyte_b660_aorus_pro.webp"
        },
        {
            "name": "Gigabyte B660M DS3H",
            "file": "gigabyte_b660m_ds3h.webp"
        },
        {
            "name": "Gigabyte B760 AORUS ELITE",
            "file": "gigabyte_b760_aorus_elite.webp"
        },
        {
            "name": "Gigabyte H610M H",
            "file": "gigabyte_h610m_h.webp"
        },
        {
            "name": "Gigabyte X570 AORUS ELITE",
            "file": "gigabyte_x570_aorus_elite.webp"
        },
        {
            "name": "Gigabyte X670 AORUS ELITE",
            "file": "gigabyte_x670_aorus_elite.webp"
        },
        {
            "name": "Gigabyte X670E AORUS MASTER",
            "file": "gigabyte_x670e_aorus_master.webp"
        },
        {
            "name": "Gigabyte Z690 AORUS ELITE",
            "file": "gigabyte_z690_aorus_elite.webp"
        },
        {
            "name": "Gigabyte Z790 AORUS ELITE",
            "file": "gigabyte_z790_aorus_elite.webp"
        },
        {
            "name": "MSI B450M PRO-VDH MAX",
            "file": "msi_b450m_pro_vdh_max.webp"
        },
        {
            "name": "MSI B550M PRO-VDH WIFI",
            "file": "msi_b550m_pro_vdh_wifi.webp"
        },
        {
            "name": "MSI MAG B550 TOMAHAWK",
            "file": "msi_mag_b550_tomahawk.webp"
        },
        {
            "name": "MSI MAG B660 TOMAHAWK",
            "file": "msi_mag_b660_tomahawk.webp"
        },
        {
            "name": "MSI MEG Z690 UNIFY",
            "file": "msi_meg_z690_unify.webp"
        },
        {
            "name": "MSI MPG B550 GAMING PLUS",
            "file": "msi_mpg_b550_gaming_plus.webp"
        },
        {
            "name": "MSI MPG B760 GAMING PLUS",
            "file": "msi_mpg_b760_gaming_plus.webp"
        },
        {
            "name": "MSI MPG X670E CARBON",
            "file": "msi_mpg_x670e_carbon.webp"
        },
        {
            "name": "MSI PRO B660M-A",
            "file": "msi_pro_b660m_a.webp"
        },
        {
            "name": "MSI PRO H610M-B",
            "file": "msi_pro_h610m_b.webp"
        },
        {
            "name": "MSI PRO X670-P WIFI",
            "file": "msi_pro_x670_p_wifi.webp"
        },
        {
            "name": "MSI PRO Z790-A",
            "file": "msi_pro_z790_a.webp"
        }
    ],
    "ram": [
        {
            "name": "ADATA XPG Gammix D10 16GB DDR4",
            "file": "adata_xpg_gammix_d10_16gb_ddr4.webp"
        },
        {
            "name": "ADATA XPG Lancer 16GB DDR5",
            "file": "adata_xpg_lancer_16gb_ddr5.webp"
        },
        {
            "name": "ADATA XPG Lancer 32GB DDR5",
            "file": "adata_xpg_lancer_32gb_ddr5.webp"
        },
        {
            "name": "ADATA XPG Spectrix D50 16GB DDR4",
            "file": "adata_xpg_spectrix_d50_16gb_ddr4.webp"
        },
        {
            "name": "ADATA XPG Spectrix D50 32GB DDR4",
            "file": "adata_xpg_spectrix_d50_32gb_ddr4.webp"
        },
        {
            "name": "Corsair Vengeance DDR5 16GB 5200",
            "file": "corsair_vengeance_ddr5_16gb_5200.webp"
        },
        {
            "name": "Corsair Vengeance DDR5 32GB 5600",
            "file": "corsair_vengeance_ddr5_32gb_5600.webp"
        },
        {
            "name": "Corsair Vengeance LPX 16GB DDR4 3200",
            "file": "corsair_vengeance_lpx_16gb_ddr4_3200.webp"
        },
        {
            "name": "Corsair Vengeance LPX 32GB DDR4 3200",
            "file": "corsair_vengeance_lpx_32gb_ddr4_3200.webp"
        },
        {
            "name": "Corsair Vengeance LPX 8GB DDR4 3200",
            "file": "corsair_vengeance_lpx_8gb_ddr4_3200.webp"
        },
        {
            "name": "Corsair Vengeance RGB Pro 16GB DDR4 3600",
            "file": "corsair_vengeance_rgb_pro_16gb_ddr4_3600.webp"
        },
        {
            "name": "Corsair Vengeance RGB Pro 32GB DDR4 3600",
            "file": "corsair_vengeance_rgb_pro_32gb_ddr4_3600.webp"
        },
        {
            "name": "Crucial 16GB DDR4 3200",
            "file": "crucial_16gb_ddr4_3200.webp"
        },
        {
            "name": "Crucial 16GB DDR5 4800",
            "file": "crucial_16gb_ddr5_4800.webp"
        },
        {
            "name": "Crucial 32GB DDR4 3200",
            "file": "crucial_32gb_ddr4_3200.webp"
        },
        {
            "name": "Crucial 32GB DDR5 5600",
            "file": "crucial_32gb_ddr5_5600.webp"
        },
        {
            "name": "Crucial 8GB DDR4 2666",
            "file": "crucial_8gb_ddr4_2666.webp"
        },
        {
            "name": "G.Skill Ripjaws V 16GB DDR4 3200",
            "file": "g_skill_ripjaws_v_16gb_ddr4_3200.webp"
        },
        {
            "name": "G.Skill Ripjaws V 32GB DDR4 3200",
            "file": "g_skill_ripjaws_v_32gb_ddr4_3200.webp"
        },
        {
            "name": "G.Skill Ripjaws V 8GB DDR4 3200",
            "file": "g_skill_ripjaws_v_8gb_ddr4_3200.webp"
        },
        {
            "name": "G.Skill Trident Z 16GB DDR4 3600",
            "file": "g_skill_trident_z_16gb_ddr4_3600.webp"
        },
        {
            "name": "G.Skill Trident Z 32GB DDR4 3600",
            "file": "g_skill_trident_z_32gb_ddr4_3600.webp"
        },
        {
            "name": "G.Skill Trident Z RGB 32GB DDR4 3600",
            "file": "g_skill_trident_z_rgb_32gb_ddr4_3600.webp"
        },
        {
            "name": "G.Skill Trident Z5 16GB DDR5 5600",
            "file": "g_skill_trident_z5_16gb_ddr5_5600.webp"
        },
        {
            "name": "G.Skill Trident Z5 32GB DDR5 6000",
            "file": "g_skill_trident_z5_32gb_ddr5_6000.webp"
        },
        {
            "name": "Kingston Fury Beast 16GB DDR4 3200",
            "file": "kingston_fury_beast_16gb_ddr4_3200.webp"
        },
        {
            "name": "Kingston Fury Beast 16GB DDR5 5200",
            "file": "kingston_fury_beast_16gb_ddr5_5200.webp"
        },
        {
            "name": "Kingston Fury Beast 32GB DDR4 3200",
            "file": "kingston_fury_beast_32gb_ddr4_3200.webp"
        },
        {
            "name": "Kingston Fury Beast 32GB DDR5 5200",
            "file": "kingston_fury_beast_32gb_ddr5_5200.webp"
        },
        {
            "name": "Kingston Fury Beast 8GB DDR4 3200",
            "file": "kingston_fury_beast_8gb_ddr4_3200.webp"
        },
        {
            "name": "Kingston Fury Renegade 16GB DDR4 3600",
            "file": "kingston_fury_renegade_16gb_ddr4_3600.webp"
        },
        {
            "name": "Kingston Fury Renegade 32GB DDR4 3600",
            "file": "kingston_fury_renegade_32gb_ddr4_3600.webp"
        },
        {
            "name": "Kingston ValueRAM 16GB DDR4",
            "file": "kingston_valueram_16gb_ddr4.webp"
        },
        {
            "name": "Kingston ValueRAM 32GB DDR4",
            "file": "kingston_valueram_32gb_ddr4.webp"
        },
        {
            "name": "Kingston ValueRAM 8GB DDR4",
            "file": "kingston_valueram_8gb_ddr4.webp"
        },
        {
            "name": "Patriot Viper RGB 16GB DDR4",
            "file": "patriot_viper_rgb_16gb_ddr4.webp"
        },
        {
            "name": "Patriot Viper RGB 32GB DDR4",
            "file": "patriot_viper_rgb_32gb_ddr4.webp"
        },
        {
            "name": "Patriot Viper Steel 16GB DDR4",
            "file": "patriot_viper_steel_16gb_ddr4.webp"
        },
        {
            "name": "Patriot Viper Steel 32GB DDR4",
            "file": "patriot_viper_steel_32gb_ddr4.webp"
        },
        {
            "name": "Samsung 16GB DDR4 3200",
            "file": "samsung_16gb_ddr4_3200.webp"
        },
        {
            "name": "Samsung 16GB DDR5 4800",
            "file": "samsung_16gb_ddr5_4800.webp"
        },
        {
            "name": "Samsung 32GB DDR4 3200",
            "file": "samsung_32gb_ddr4_3200.webp"
        },
        {
            "name": "Samsung 32GB DDR5 5600",
            "file": "samsung_32gb_ddr5_5600.webp"
        },
        {
            "name": "Samsung 8GB DDR4 3200",
            "file": "samsung_8gb_ddr4_3200.webp"
        },
        {
            "name": "TeamGroup Delta RGB 16GB DDR4",
            "file": "teamgroup_delta_rgb_16gb_ddr4.webp"
        },
        {
            "name": "TeamGroup Delta RGB 32GB DDR4",
            "file": "teamgroup_delta_rgb_32gb_ddr4.webp"
        },
        {
            "name": "TeamGroup T-Force Vulcan 16GB DDR4",
            "file": "teamgroup_t_force_vulcan_16gb_ddr4.webp"
        },
        {
            "name": "TeamGroup T-Force Vulcan 32GB DDR4",
            "file": "teamgroup_t_force_vulcan_32gb_ddr4.webp"
        }
    ],
    "storage": [
        {
            "name": "ADATA Legend 710 1TB",
            "file": "adata_legend_710_1tb.webp"
        },
        {
            "name": "ADATA Legend 960 1TB",
            "file": "adata_legend_960_1tb.webp"
        },
        {
            "name": "ADATA SU650 240GB",
            "file": "adata_su650_240gb.webp"
        },
        {
            "name": "ADATA SU650 480GB",
            "file": "adata_su650_480gb.webp"
        },
        {
            "name": "ADATA XPG GAMMIX S50 1TB",
            "file": "adata_xpg_gammix_s50_1tb.webp"
        },
        {
            "name": "ADATA XPG SX8200 Pro 1TB",
            "file": "adata_xpg_sx8200_pro_1tb.webp"
        },
        {
            "name": "Crucial BX500 240GB",
            "file": "crucial_bx500_240gb.webp"
        },
        {
            "name": "Crucial BX500 480GB",
            "file": "crucial_bx500_480gb.webp"
        },
        {
            "name": "Crucial MX500 1TB",
            "file": "crucial_mx500_1tb.webp"
        },
        {
            "name": "Crucial MX500 500GB",
            "file": "crucial_mx500_500gb.webp"
        },
        {
            "name": "Crucial P3 1TB",
            "file": "crucial_p3_1tb.webp"
        },
        {
            "name": "Crucial P3 500GB",
            "file": "crucial_p3_500gb.webp"
        },
        {
            "name": "Crucial P5 Plus 1TB",
            "file": "crucial_p5_plus_1tb.webp"
        },
        {
            "name": "Kingston A400 240GB",
            "file": "kingston_a400_240gb.webp"
        },
        {
            "name": "Kingston A400 480GB",
            "file": "kingston_a400_480gb.webp"
        },
        {
            "name": "Kingston A400 960GB",
            "file": "kingston_a400_960gb.webp"
        },
        {
            "name": "Kingston NV1 1TB",
            "file": "kingston_nv1_1tb.webp"
        },
        {
            "name": "Kingston NV1 500GB",
            "file": "kingston_nv1_500gb.webp"
        },
        {
            "name": "Kingston NV2 1TB",
            "file": "kingston_nv2_1tb.webp"
        },
        {
            "name": "Kingston NV2 2TB",
            "file": "kingston_nv2_2tb.webp"
        },
        {
            "name": "Kingston NV2 500GB",
            "file": "kingston_nv2_500gb.webp"
        },
        {
            "name": "Samsung 870 EVO 1TB",
            "file": "samsung_870_evo_1tb.webp"
        },
        {
            "name": "Samsung 870 EVO 2TB",
            "file": "samsung_870_evo_2tb.webp"
        },
        {
            "name": "Samsung 870 EVO 500GB",
            "file": "samsung_870_evo_500gb.webp"
        },
        {
            "name": "Samsung 970 EVO Plus 1TB",
            "file": "samsung_970_evo_plus_1tb.webp"
        },
        {
            "name": "Samsung 970 EVO Plus 500GB",
            "file": "samsung_970_evo_plus_500gb.webp"
        },
        {
            "name": "Samsung 980 1TB",
            "file": "samsung_980_1tb.webp"
        },
        {
            "name": "Samsung 980 500GB",
            "file": "samsung_980_500gb.webp"
        },
        {
            "name": "Samsung 980 PRO 1TB",
            "file": "samsung_980_pro_1tb.webp"
        },
        {
            "name": "Samsung 980 PRO 2TB",
            "file": "samsung_980_pro_2tb.webp"
        },
        {
            "name": "Seagate BarraCuda 1TB HDD",
            "file": "seagate_barracuda_1tb_hdd.webp"
        },
        {
            "name": "Seagate BarraCuda 2TB HDD",
            "file": "seagate_barracuda_2tb_hdd.webp"
        },
        {
            "name": "Seagate BarraCuda 4TB HDD",
            "file": "seagate_barracuda_4tb_hdd.webp"
        },
        {
            "name": "Toshiba P300 1TB",
            "file": "toshiba_p300_1tb.webp"
        },
        {
            "name": "Toshiba P300 2TB",
            "file": "toshiba_p300_2tb.webp"
        },
        {
            "name": "Toshiba X300 4TB",
            "file": "toshiba_x300_4tb.webp"
        },
        {
            "name": "WD Black HDD 2TB",
            "file": "wd_black_hdd_2tb.webp"
        },
        {
            "name": "WD Black SN770 1TB",
            "file": "wd_black_sn770_1tb.webp"
        },
        {
            "name": "WD Black SN850X 1TB",
            "file": "wd_black_sn850x_1tb.webp"
        },
        {
            "name": "WD Blue 1TB",
            "file": "wd_blue_1tb.webp"
        },
        {
            "name": "WD Blue 500GB",
            "file": "wd_blue_500gb.webp"
        },
        {
            "name": "WD Blue HDD 1TB",
            "file": "wd_blue_hdd_1tb.webp"
        },
        {
            "name": "WD Blue HDD 2TB",
            "file": "wd_blue_hdd_2tb.webp"
        },
        {
            "name": "WD Blue SN570 1TB",
            "file": "wd_blue_sn570_1tb.webp"
        },
        {
            "name": "WD Blue SN570 500GB",
            "file": "wd_blue_sn570_500gb.webp"
        },
        {
            "name": "WD Green 240GB",
            "file": "wd_green_240gb.webp"
        },
        {
            "name": "WD Green 480GB",
            "file": "wd_green_480gb.webp"
        }
    ],
    "psu": [
        {
            "name": "ASUS TUF Gaming 650W",
            "file": "asus_tuf_gaming_650w.webp"
        },
        {
            "name": "ASUS TUF Gaming 750W",
            "file": "asus_tuf_gaming_750w.webp"
        },
        {
            "name": "Aerocool KCAS 600",
            "file": "aerocool_kcas_600.webp"
        },
        {
            "name": "Aerocool KCAS 700",
            "file": "aerocool_kcas_700.webp"
        },
        {
            "name": "Aerocool VX 500",
            "file": "aerocool_vx_500.webp"
        },
        {
            "name": "Aerocool VX 600",
            "file": "aerocool_vx_600.webp"
        },
        {
            "name": "Be Quiet Pure Power 11 600W",
            "file": "be_quiet_pure_power_11_600w.webp"
        },
        {
            "name": "Be Quiet Pure Power 11 700W",
            "file": "be_quiet_pure_power_11_700w.webp"
        },
        {
            "name": "Be Quiet Straight Power 11 750W",
            "file": "be_quiet_straight_power_11_750w.webp"
        },
        {
            "name": "Be Quiet System Power 9 500W",
            "file": "be_quiet_system_power_9_500w.webp"
        },
        {
            "name": "Be Quiet System Power 9 600W",
            "file": "be_quiet_system_power_9_600w.webp"
        },
        {
            "name": "Chieftec GPA-500S",
            "file": "chieftec_gpa_500s.webp"
        },
        {
            "name": "Chieftec GPA-600S",
            "file": "chieftec_gpa_600s.webp"
        },
        {
            "name": "Chieftec Proton 650W",
            "file": "chieftec_proton_650w.webp"
        },
        {
            "name": "Chieftec Proton 750W",
            "file": "chieftec_proton_750w.webp"
        },
        {
            "name": "Cooler Master MWE 500",
            "file": "cooler_master_mwe_500.webp"
        },
        {
            "name": "Cooler Master MWE 600",
            "file": "cooler_master_mwe_600.webp"
        },
        {
            "name": "Cooler Master MWE 700",
            "file": "cooler_master_mwe_700.webp"
        },
        {
            "name": "Cooler Master MWE Gold 650",
            "file": "cooler_master_mwe_gold_650.webp"
        },
        {
            "name": "Cooler Master MWE Gold 750",
            "file": "cooler_master_mwe_gold_750.webp"
        },
        {
            "name": "Corsair CV450",
            "file": "corsair_cv450.webp"
        },
        {
            "name": "Corsair CV550",
            "file": "corsair_cv550.webp"
        },
        {
            "name": "Corsair CV650",
            "file": "corsair_cv650.webp"
        },
        {
            "name": "Corsair CX550",
            "file": "corsair_cx550.webp"
        },
        {
            "name": "Corsair CX650",
            "file": "corsair_cx650.webp"
        },
        {
            "name": "Corsair RM1000x",
            "file": "corsair_rm1000x.webp"
        },
        {
            "name": "Corsair RM650",
            "file": "corsair_rm650.webp"
        },
        {
            "name": "Corsair RM750",
            "file": "corsair_rm750.webp"
        },
        {
            "name": "Corsair RM850",
            "file": "corsair_rm850.webp"
        },
        {
            "name": "Deepcool DN500",
            "file": "deepcool_dn500.webp"
        },
        {
            "name": "Deepcool DQ650-M",
            "file": "deepcool_dq650_m.webp"
        },
        {
            "name": "Deepcool DQ750-M",
            "file": "deepcool_dq750_m.webp"
        },
        {
            "name": "Deepcool PK500D",
            "file": "deepcool_pk500d.webp"
        },
        {
            "name": "Deepcool PK600D",
            "file": "deepcool_pk600d.webp"
        },
        {
            "name": "Deepcool PK700D",
            "file": "deepcool_pk700d.webp"
        },
        {
            "name": "Gigabyte P550B",
            "file": "gigabyte_p550b.webp"
        },
        {
            "name": "Gigabyte P650B",
            "file": "gigabyte_p650b.webp"
        },
        {
            "name": "Gigabyte UD750GM",
            "file": "gigabyte_ud750gm.webp"
        },
        {
            "name": "Gigabyte UD850GM",
            "file": "gigabyte_ud850gm.webp"
        },
        {
            "name": "MSI MAG A650BN",
            "file": "msi_mag_a650bn.webp"
        },
        {
            "name": "MSI MAG A750GL",
            "file": "msi_mag_a750gl.webp"
        },
        {
            "name": "Thermaltake Smart 500W",
            "file": "thermaltake_smart_500w.webp"
        },
        {
            "name": "Thermaltake Smart 600W",
            "file": "thermaltake_smart_600w.webp"
        },
        {
            "name": "Thermaltake Toughpower 650W",
            "file": "thermaltake_toughpower_650w.webp"
        },
        {
            "name": "Thermaltake Toughpower 750W",
            "file": "thermaltake_toughpower_750w.webp"
        },
        {
            "name": "Zalman GigaMax 650W",
            "file": "zalman_gigamax_650w.webp"
        },
        {
            "name": "Zalman GigaMax 750W",
            "file": "zalman_gigamax_750w.webp"
        },
        {
            "name": "Zalman ZM500",
            "file": "zalman_zm500.webp"
        },
        {
            "name": "Zalman ZM600",
            "file": "zalman_zm600.webp"
        }
    ],
    "case": [
        {
            "name": "ASUS TUF GT301",
            "file": "asus_tuf_gt301.webp"
        },
        {
            "name": "ASUS TUF GT501",
            "file": "asus_tuf_gt501.webp"
        },
        {
            "name": "Aerocool Aero One",
            "file": "aerocool_aero_one.webp"
        },
        {
            "name": "Aerocool Bolt",
            "file": "aerocool_bolt.webp"
        },
        {
            "name": "Aerocool Cylon",
            "file": "aerocool_cylon.webp"
        },
        {
            "name": "Aerocool Rift",
            "file": "aerocool_rift.webp"
        },
        {
            "name": "Cooler Master H500",
            "file": "cooler_master_h500.webp"
        },
        {
            "name": "Cooler Master HAF 500",
            "file": "cooler_master_haf_500.webp"
        },
        {
            "name": "Cooler Master MasterBox MB311L",
            "file": "cooler_master_masterbox_mb311l.webp"
        },
        {
            "name": "Cooler Master MasterBox Q300L",
            "file": "cooler_master_masterbox_q300l.webp"
        },
        {
            "name": "Cooler Master MasterBox TD500",
            "file": "cooler_master_masterbox_td500.webp"
        },
        {
            "name": "Corsair 275R",
            "file": "corsair_275r.webp"
        },
        {
            "name": "Corsair 4000D",
            "file": "corsair_4000d.webp"
        },
        {
            "name": "Corsair 5000D",
            "file": "corsair_5000d.webp"
        },
        {
            "name": "Corsair Carbide SPEC-05",
            "file": "corsair_carbide_spec_05.webp"
        },
        {
            "name": "Corsair iCUE 220T",
            "file": "corsair_icue_220t.webp"
        },
        {
            "name": "Deepcool CG540",
            "file": "deepcool_cg540.webp"
        },
        {
            "name": "Deepcool CH370",
            "file": "deepcool_ch370.webp"
        },
        {
            "name": "Deepcool CK560",
            "file": "deepcool_ck560.webp"
        },
        {
            "name": "Deepcool Matrexx 30",
            "file": "deepcool_matrexx_30.webp"
        },
        {
            "name": "Deepcool Matrexx 40",
            "file": "deepcool_matrexx_40.webp"
        },
        {
            "name": "Deepcool Matrexx 55",
            "file": "deepcool_matrexx_55.webp"
        },
        {
            "name": "Fractal Design Define 7",
            "file": "fractal_design_define_7.webp"
        },
        {
            "name": "Fractal Design Focus G",
            "file": "fractal_design_focus_g.webp"
        },
        {
            "name": "Fractal Design Meshify C",
            "file": "fractal_design_meshify_c.webp"
        },
        {
            "name": "Fractal Design Pop Air",
            "file": "fractal_design_pop_air.webp"
        },
        {
            "name": "Gigabyte C200",
            "file": "gigabyte_c200.webp"
        },
        {
            "name": "Gigabyte C300",
            "file": "gigabyte_c300.webp"
        },
        {
            "name": "MSI MAG Forge 100R",
            "file": "msi_mag_forge_100r.webp"
        },
        {
            "name": "MSI MAG Vampiric 100R",
            "file": "msi_mag_vampiric_100r.webp"
        },
        {
            "name": "MSI MPG GUNGNIR 110R",
            "file": "msi_mpg_gungnir_110r.webp"
        },
        {
            "name": "NZXT H210",
            "file": "nzxt_h210.webp"
        },
        {
            "name": "NZXT H5 Flow",
            "file": "nzxt_h5_flow.webp"
        },
        {
            "name": "NZXT H510 Elite",
            "file": "nzxt_h510_elite.webp"
        },
        {
            "name": "NZXT H510",
            "file": "nzxt_h510.webp"
        },
        {
            "name": "NZXT H7 Flow",
            "file": "nzxt_h7_flow.webp"
        },
        {
            "name": "NZXT H9 Flow",
            "file": "nzxt_h9_flow.webp"
        },
        {
            "name": "Thermaltake S100",
            "file": "thermaltake_s100.webp"
        },
        {
            "name": "Thermaltake V200",
            "file": "thermaltake_v200.webp"
        },
        {
            "name": "Thermaltake Versa H15",
            "file": "thermaltake_versa_h15.webp"
        },
        {
            "name": "Thermaltake Versa H18",
            "file": "thermaltake_versa_h18.webp"
        },
        {
            "name": "Zalman N4",
            "file": "zalman_n4.webp"
        },
        {
            "name": "Zalman R2",
            "file": "zalman_r2.webp"
        },
        {
            "name": "Zalman S2",
            "file": "zalman_s2.webp"
        },
        {
            "name": "Zalman T7",
            "file": "zalman_t7.webp"
        },
        {
            "name": "Zalman Z1",
            "file": "zalman_z1.webp"
        },
        {
            "name": "Zalman Z3 Plus",
            "file": "zalman_z3_plus.webp"
        },
        {
            "name": "Zalman i3 Neo",
            "file": "zalman_i3_neo.webp"
        },
        {
            "name": "Zalman i3",
            "file": "zalman_i3.webp"
        }
    ]
}


def add_component(**kwargs):
    kwargs.setdefault('source_name', 'Локальный каталог')
    kwargs.setdefault('source_url', '')
    kwargs.setdefault('description', '')
    return Component(**kwargs)


def _seed_users():
    admin = User(username='admin', email='admin@example.com', is_admin=True)
    admin.set_password('admin123')
    student = User(username='student', email='student@example.com')
    student.set_password('student123')
    db.session.add_all([admin, student])


def _component_image_path(category: str, filename: str) -> str:
    return f'/static/images/components/{category}/{filename}'


def _build_image_path(idx: int) -> str:
    files = sorted([f.name for f in BUILDS_DIR.iterdir() if f.is_file() and f.suffix.lower() in {'.jpg', '.jpeg', '.png', '.webp', '.svg'}])
    if not files:
        return ''
    return f'/static/images/builds/{files[idx % len(files)]}'


def _first_brand(name: str) -> str:
    return name.split()[0]


def _cpu_socket(name: str) -> str:
    n = name.lower()
    if 'intel' in n:
        return 'LGA1700'
    if 'ryzen 7 7800x3d' in n or 'ryzen 9 79' in n or 'ryzen 5 7600' in n or 'ryzen 7 7700x' in n:
        return 'AM5'
    return 'AM4'


def _cpu_price(name: str) -> float:
    n = name.lower()
    if 'celeron' in n:
        return 4990
    if 'pentium' in n:
        return 6490
    if 'athlon' in n:
        return 5790
    if 'i3' in n or 'ryzen 3' in n:
        return 9990
    if 'i5' in n or 'ryzen 5' in n:
        if '7600x' in n or '7600' in n or '5600x' in n or '13600k' in n or '13400f' in n:
            return 18990
        return 14990
    if 'i7' in n or 'ryzen 7' in n:
        if '7800x3d' in n:
            return 38990
        return 27990
    if 'i9' in n or 'ryzen 9' in n:
        if '7950x3d' in n or '13900k' in n:
            return 58990
        return 45990
    return 15990


def _cpu_tdp(name: str) -> int:
    n = name.lower()
    if 'i9' in n or 'ryzen 9' in n:
        return 125
    if 'i7' in n or 'ryzen 7' in n:
        return 105
    if 'i5' in n or 'ryzen 5' in n:
        return 65
    return 55


def _gpu_price(name: str) -> float:
    prices = {
        'GTX 1050 Ti': 8990, 'GTX 1060': 10990, 'GTX 1070': 12990, 'GTX 1080': 15990, 'GTX 1080 Ti': 18990,
        'GTX 1650': 13990, 'GTX 1660': 14990, 'GTX 1660 Super': 16990, 'GTX 1660 Ti': 17990,
        'RTX 3050': 22990, 'RTX 3060': 27990, 'RTX 3060 Ti': 33990, 'RTX 3070': 41990, 'RTX 3070 Ti': 48990,
        'RTX 3080': 62990, 'RTX 3080 Ti': 72990, 'RTX 3090': 99990, 'RTX 3090 Ti': 114990,
        'RTX 4060': 32990, 'RTX 4060 Ti': 41990, 'RTX 4070': 61990, 'RTX 4070 Super': 69990,
        'RTX 4070 Ti': 82990, 'RTX 4080': 124990, 'RTX 4090': 224990,
        'RX 550': 6990, 'RX 560': 7990, 'RX 570': 9990, 'RX 580': 11990, 'RX 590': 12990,
        'RX 5500 XT': 14990, 'RX 5600 XT': 17990, 'RX 5700 XT': 23990,
        'RX 6500 XT': 16990, 'RX 6600': 23990, 'RX 6600 XT': 27990, 'RX 6650 XT': 31990,
        'RX 6700 XT': 38990, 'RX 6750 XT': 43990, 'RX 6800': 53990, 'RX 6800 XT': 62990,
        'RX 6900 XT': 79990, 'RX 6950 XT': 89990, 'RX 7600': 28990, 'RX 7700 XT': 47990,
        'RX 7800 XT': 61990, 'RX 7900 XT': 98990, 'RX 7900 XTX': 119990,
    }
    return prices.get(name, 29990)


def _gpu_memory(name: str) -> int:
    mapping = {
        'GTX 1050 Ti': 4, 'GTX 1060': 6, 'GTX 1070': 8, 'GTX 1080': 8, 'GTX 1080 Ti': 11, 'GTX 1650': 4,
        'GTX 1660': 6, 'GTX 1660 Super': 6, 'GTX 1660 Ti': 6, 'RTX 3050': 8, 'RTX 3060': 12,
        'RTX 3060 Ti': 8, 'RTX 3070': 8, 'RTX 3070 Ti': 8, 'RTX 3080': 10, 'RTX 3080 Ti': 12,
        'RTX 3090': 24, 'RTX 3090 Ti': 24, 'RTX 4060': 8, 'RTX 4060 Ti': 8, 'RTX 4070': 12,
        'RTX 4070 Super': 12, 'RTX 4070 Ti': 12, 'RTX 4080': 16, 'RTX 4090': 24,
        'RX 550': 4, 'RX 560': 4, 'RX 570': 8, 'RX 580': 8, 'RX 590': 8, 'RX 5500 XT': 8,
        'RX 5600 XT': 6, 'RX 5700 XT': 8, 'RX 6500 XT': 4, 'RX 6600': 8, 'RX 6600 XT': 8,
        'RX 6650 XT': 8, 'RX 6700 XT': 12, 'RX 6750 XT': 12, 'RX 6800': 16, 'RX 6800 XT': 16,
        'RX 6900 XT': 16, 'RX 6950 XT': 16, 'RX 7600': 8, 'RX 7700 XT': 12, 'RX 7800 XT': 16,
        'RX 7900 XT': 20, 'RX 7900 XTX': 24,
    }
    return mapping.get(name, 8)


def _gpu_tdp(name: str) -> int:
    n = name
    if '4090' in n: return 450
    if '4080' in n or '7900 XTX' in n: return 355
    if '3090' in n or '7900 XT' in n: return 320
    if '3080 Ti' in n or '6950 XT' in n: return 320
    if '3080' in n or '6900 XT' in n or '7800 XT' in n: return 300
    if '4070 Ti' in n or '6800 XT' in n: return 285
    if '4070' in n or '4070 Super' in n or '7700 XT' in n: return 220
    if '3070 Ti' in n or '6800' in n: return 290
    if '3070' in n or '6750 XT' in n: return 220
    if '3060 Ti' in n or '6700 XT' in n: return 200
    if '3060' in n or '4060 Ti' in n or '6650 XT' in n: return 170
    if '4060' in n or '7600' in n or '6600 XT' in n: return 165
    if '6600' in n or '6500 XT' in n: return 132
    if '1660' in n: return 125
    if '1650' in n or '1050 Ti' in n: return 75
    return 150


def _mobo_socket(name: str) -> str:
    n = name.upper()
    if any(x in n for x in ['B450', 'B550', 'X570']):
        return 'AM4'
    if any(x in n for x in ['X670', 'A620', 'B650', 'X670E']):
        return 'AM5'
    return 'LGA1700'


def _mobo_chipset(name: str) -> str:
    for chip in ['B450', 'B550', 'X570', 'H610', 'B660', 'B760', 'Z690', 'Z790', 'X670', 'X670E', 'A620']:
        if chip in name.upper():
            return chip
    return ''


def _mobo_ram(name: str) -> str:
    n = name.upper()
    if any(x in n for x in ['X670', 'X670E', 'B650', 'A620', 'Z790']):
        return 'DDR5'
    if 'B760' in n and 'ASUS ROG STRIX B760-F' in name:
        return 'DDR5'
    if 'MSI PRO Z790-A' in name:
        return 'DDR5'
    return 'DDR4'


def _mobo_form(name: str) -> str:
    micro = ['M-K', 'M PRO', 'M DS3H', 'M-HDV', 'M-A', 'M H']
    if any(x in name for x in micro):
        return 'Micro-ATX'
    return 'ATX'


def _mobo_price(name: str) -> float:
    n = name.upper()
    if 'H610' in n: return 7490
    if 'B450' in n: return 8990
    if 'B550' in n: return 12990
    if 'A620' in n: return 11490
    if 'B660' in n: return 13990
    if 'B760' in n: return 16990
    if 'X570' in n: return 20990
    if 'X670E' in n: return 36990
    if 'X670' in n: return 27990
    if 'Z790' in n: return 28990
    if 'Z690' in n: return 24990
    return 14990


def _ram_specs(name: str):
    n = name.upper()
    ram_type = 'DDR5' if 'DDR5' in n else 'DDR4'
    cap_match = __import__('re').search(r'(\d+)GB', n)
    capacity = int(cap_match.group(1)) if cap_match else 16
    speed_match = __import__('re').search(r'DDR[45]\s*(\d+)|DDR[45]-(\d+)', n)
    speed = 3200
    if speed_match:
        speed = int(next(g for g in speed_match.groups() if g))
    base = 3490
    if ram_type == 'DDR5': base += 4000
    if capacity >= 32: base += 3000
    if capacity >= 64: base += 12000
    if speed >= 5600: base += 2500
    return ram_type, capacity, speed, float(base)


def _storage_specs(name: str):
    n = name.upper()
    if 'HDD' in n or 'BARRACUDA' in n or 'P300' in n or 'X300' in n or 'BLUE HDD' in n or 'BLACK HDD' in n:
        stype = 'HDD'
    elif 'NV' in n or 'SN' in n or 'P3' in n or 'P5' in n or 'SX' in n or '970' in n or '980' in n or 'PRO' in n or 'LEGEND' in n:
        stype = 'NVMe SSD'
    else:
        stype = 'SATA SSD'
    m = __import__('re').search(r'(\d+)TB', n)
    if m:
        capacity = int(m.group(1)) * 1000
    else:
        m = __import__('re').search(r'(\d+)GB', n)
        capacity = int(m.group(1)) if m else 1000
    price = 3290
    if stype == 'NVMe SSD': price += 1200
    if stype == 'HDD': price = 3990
    if capacity >= 1000: price += 2200
    if capacity >= 2000: price += 4200
    if capacity >= 4000: price += 8500
    return stype, capacity, float(price)


def _psu_specs(name: str):
    m = __import__('re').search(r'(\d{3,4})W', name.upper())
    wattage = int(m.group(1)) if m else 650
    price = {450:3490,500:3990,550:4490,600:4990,650:5990,700:6990,750:8490,850:10990,1000:14990}.get(wattage, 6990)
    return wattage, float(price)


def _case_specs(name: str):
    micro_names = {'Thermaltake Versa H15', 'Thermaltake Versa H18', 'Cooler Master MasterBox Q300L', 'Thermaltake S100', 'NZXT H210'}
    form = 'Micro-ATX' if name in micro_names else 'ATX'
    price = 3990 if form == 'Micro-ATX' else 6290
    if any(x in name for x in ['GT501', '5000D', 'H9 Flow', 'Define 7']):
        price = 14990
    elif any(x in name for x in ['4000D', 'TD500', 'H500', 'H7 Flow', 'Pop Air', 'Meshify C']):
        price = 9990
    return form, float(price)


def _build_components_from_photos():
    items = []
    for category, products in PRODUCTS.items():
        for item in products:
            name = item['name']
            image_url = _component_image_path(category, item['file'])
            brand = _first_brand(name)
            common = dict(name=name, category=category, brand=brand, model=name, image_url=image_url)
            if category == 'cpu':
                items.append(add_component(**common, price=_cpu_price(name), socket=_cpu_socket(name), tdp=_cpu_tdp(name), description=f'{name}. Локальная карточка из каталога.'))
            elif category == 'gpu':
                items.append(add_component(**common, price=_gpu_price(name), gpu_memory=_gpu_memory(name), tdp=_gpu_tdp(name), description=f'{name}. Локальная карточка видеокарты.'))
            elif category == 'motherboard':
                items.append(add_component(**common, price=_mobo_price(name), socket=_mobo_socket(name), chipset=_mobo_chipset(name), ram_type=_mobo_ram(name), form_factor=_mobo_form(name), description=f'{name}. Плата {_mobo_chipset(name)} для сокета {_mobo_socket(name)}.'))
            elif category == 'ram':
                ram_type, capacity, speed, price = _ram_specs(name)
                items.append(add_component(**common, price=price, ram_type=ram_type, ram_capacity=capacity, speed_mhz=speed, description=f'{capacity} ГБ {ram_type} {speed} МГц.'))
            elif category == 'storage':
                stype, capacity, price = _storage_specs(name)
                items.append(add_component(**common, price=price, storage_type=stype, storage_capacity=capacity, description=f'{stype}, {capacity if capacity < 1000 else capacity//1000} {"ГБ" if capacity < 1000 else "ТБ"}.'))
            elif category == 'psu':
                wattage, price = _psu_specs(name)
                items.append(add_component(**common, price=price, wattage=wattage, description=f'Блок питания {wattage} Вт.'))
            elif category == 'case':
                form_factor, price = _case_specs(name)
                items.append(add_component(**common, price=price, form_factor=form_factor, description=f'Корпус под платы {form_factor} и ATX.'))
    return items


def _component_pools():
    by_category = {}
    for category in ['cpu', 'gpu', 'motherboard', 'ram', 'storage', 'psu', 'case']:
        by_category[category] = Component.query.filter_by(category=category).order_by(Component.price.asc()).all()
    return by_category



def _find_first(components, predicate):
    for item in components:
        if predicate(item):
            return item
    return components[0] if components else None


def _pick(pool, fallback=None, predicate=None, index=0):
    candidates = pool
    if predicate is not None:
        candidates = [x for x in pool if predicate(x)]
    if not candidates and fallback is not None:
        candidates = fallback if predicate is None else [x for x in fallback if predicate(x)]
    if not candidates:
        candidates = fallback or pool
    return candidates[index % len(candidates)] if candidates else None


def _create_ready_build(title, purpose, usage_class, performance_level, description, image_idx, items):
    items = [item for item in items if item is not None]
    budget = sum(item.price for item in items)
    build = ReadyBuild(title=title, purpose=purpose, usage_class=usage_class, performance_level=performance_level, description=description, image_url=_build_image_path(image_idx), component_summary=' / '.join(item.name for item in items), budget=budget)
    db.session.add(build)
    db.session.flush()
    for item in items:
        db.session.add(ReadyBuildItem(ready_build_id=build.id, component_id=item.id, category=item.category))


def _seed_ready_builds():
    pools = _component_pools()
    office_cpu = [c for c in pools['cpu'] if c.price <= 20000] or pools['cpu']
    gaming_cpu = [c for c in pools['cpu'] if 18000 <= c.price <= 42000] or pools['cpu']
    pro_cpu = [c for c in pools['cpu'] if c.price >= 38000] or pools['cpu']
    office_gpu = [g for g in pools['gpu'] if g.price <= 35000] or pools['gpu']
    gaming_gpu = [g for g in pools['gpu'] if 30000 <= g.price <= 80000] or pools['gpu']
    pro_gpu = [g for g in pools['gpu'] if g.price >= 80000] or pools['gpu']
    office_mobo = [m for m in pools['motherboard'] if m.price <= 16000] or pools['motherboard']
    gaming_mobo = [m for m in pools['motherboard'] if 14000 <= m.price <= 26000] or pools['motherboard']
    pro_mobo = [m for m in pools['motherboard'] if m.price >= 24000] or pools['motherboard']
    office_ram = [r for r in pools['ram'] if (r.ram_capacity or 0) <= 16] or pools['ram']
    mid_ram = [r for r in pools['ram'] if (r.ram_capacity or 0) == 32] or pools['ram']
    pro_ram = [r for r in pools['ram'] if (r.ram_capacity or 0) >= 64] or pools['ram']
    cheap_storage = [s for s in pools['storage'] if s.price <= 7000] or pools['storage']
    mid_storage = [s for s in pools['storage'] if 6500 <= s.price <= 14000] or pools['storage']
    pro_storage = [s for s in pools['storage'] if s.price >= 12000] or pools['storage']
    office_psu = [p for p in pools['psu'] if (p.wattage or 0) <= 650] or pools['psu']
    gaming_psu = [p for p in pools['psu'] if 650 <= (p.wattage or 0) <= 850] or pools['psu']
    pro_psu = [p for p in pools['psu'] if (p.wattage or 0) >= 850] or pools['psu']
    office_case = [c for c in pools['case'] if c.price <= 6500] or pools['case']
    gaming_case = [c for c in pools['case'] if 6500 <= c.price <= 12000] or pools['case']
    pro_case = [c for c in pools['case'] if c.price >= 10000] or pools['case']
    profiles = [
        ('Офисный старт', 'Офисный', 'Документы и браузер', 'Базовый'), ('Учёба и дом', 'Домашний', 'Онлайн-уроки и мультимедиа', 'Базовый'),
        ('Домашний SSD', 'Домашний', 'Быстрая повседневная работа', 'Базовый'), ('Рабочий компактный', 'Рабочий', 'Таблицы, CRM, браузер', 'Базовый'),
        ('Игровой Full HD', 'Игровой', 'Игры в 1080p', 'Средний'), ('Игровой Plus', 'Игровой', 'Игры в 1080p / стриминг', 'Средний'),
        ('Игровой 1440p', 'Игровой', 'Игры в 1440p', 'Высокий'), ('Игровой AM5', 'Игровой', 'Современная платформа DDR5', 'Высокий'),
        ('Стример', 'Игровой', 'Игры и стриминг', 'Высокий'), ('Контент-мейкер', 'Рабочий', 'Монтаж и графика', 'Высокий'),
        ('Программист', 'Рабочий', 'IDE, Docker, виртуалки', 'Средний'), ('CAD и визуализация', 'Рабочий', '3D, CAD, рендер', 'Профессиональный'),
        ('Рабочая станция AI', 'Рабочий', 'ML, рендер, compute', 'Профессиональный'), ('Топовый 4K', 'Игровой', 'Игры в 4K', 'Профессиональный'),
        ('Тихий домашний', 'Домашний', 'Минимум шума', 'Средний'), ('Семейный мультимедиа', 'Домашний', 'Фото, видео, сериалы', 'Средний'),
        ('Бухгалтерия', 'Офисный', '1С и офисные программы', 'Базовый'), ('Школьник', 'Офисный', 'Учёба и интернет', 'Базовый'),
        ('Киберспорт', 'Игровой', 'Высокий FPS в online-играх', 'Средний'), ('Игры + монтаж', 'Игровой', 'Игры и монтаж видео', 'Высокий'),
        ('Архитектор', 'Рабочий', 'Проектирование и рендер', 'Профессиональный'), ('Сервер домашний', 'Рабочий', 'Хранение и сервисы', 'Средний'),
        ('Дизайнер', 'Рабочий', 'Photoshop, Figma, Blender', 'Высокий'), ('Премиум-гейминг', 'Игровой', 'Максимальные настройки', 'Профессиональный'),
        ('AM4 выгода', 'Игровой', 'Лучшая цена/производительность', 'Средний'), ('AM5 апгрейд', 'Игровой', 'Запас на будущий апгрейд', 'Высокий'),
        ('Работа и игры', 'Универсальный', 'Офис днём, игры вечером', 'Средний'), ('Универсальный мощный', 'Универсальный', 'Все повседневные задачи и игры', 'Высокий'),
        ('Домашняя медиастанция', 'Домашний', 'Медиатека и большой накопитель', 'Средний'), ('Топовая студия', 'Рабочий', 'Студийная обработка и рендер', 'Профессиональный'),
    ]
    for idx, (title, purpose, usage_class, performance_level) in enumerate(profiles, start=1):
        if performance_level == 'Базовый':
            cpu = _pick(office_cpu, pools['cpu'], index=idx)
            mobo = _pick(office_mobo, pools['motherboard'], predicate=lambda m: m.socket == cpu.socket, index=idx)
            ram = _pick(office_ram, pools['ram'], predicate=lambda r: r.ram_type == mobo.ram_type, index=idx)
            gpu = _pick(office_gpu, pools['gpu'], index=idx)
            psu = _pick(office_psu, pools['psu'], predicate=lambda p: (p.wattage or 0) >= (gpu.tdp or 120) + 250, index=idx)
            storage = _pick(cheap_storage, pools['storage'], index=idx)
            pc_case = _pick(office_case, pools['case'], predicate=lambda c: c.form_factor in [mobo.form_factor, 'ATX'], index=idx)
        elif performance_level == 'Средний':
            cpu = _pick(gaming_cpu, pools['cpu'], index=idx)
            mobo = _pick(gaming_mobo, pools['motherboard'], predicate=lambda m: m.socket == cpu.socket, index=idx)
            ram = _pick(mid_ram, pools['ram'], predicate=lambda r: r.ram_type == mobo.ram_type, index=idx)
            gpu = _pick(gaming_gpu, pools['gpu'], index=idx)
            psu = _pick(gaming_psu, pools['psu'], predicate=lambda p: (p.wattage or 0) >= (gpu.tdp or 160) + 250, index=idx)
            storage = _pick(mid_storage, pools['storage'], index=idx)
            pc_case = _pick(gaming_case, pools['case'], predicate=lambda c: c.form_factor in [mobo.form_factor, 'ATX'], index=idx)
        elif performance_level == 'Высокий':
            cpu = _pick(gaming_cpu, pools['cpu'], index=idx*2)
            mobo = _pick(gaming_mobo + pro_mobo, pools['motherboard'], predicate=lambda m: m.socket == cpu.socket, index=idx)
            ram = _pick(mid_ram + pro_ram, pools['ram'], predicate=lambda r: r.ram_type == mobo.ram_type, index=idx)
            gpu = _pick(gaming_gpu, pools['gpu'], index=idx*2)
            psu = _pick(gaming_psu + pro_psu, pools['psu'], predicate=lambda p: (p.wattage or 0) >= (gpu.tdp or 220) + 250, index=idx)
            storage = _pick(mid_storage, pools['storage'], index=idx*2)
            pc_case = _pick(gaming_case + pro_case, pools['case'], predicate=lambda c: c.form_factor in [mobo.form_factor, 'ATX'], index=idx)
        else:
            cpu = _pick(pro_cpu, pools['cpu'], index=idx)
            mobo = _pick(pro_mobo, pools['motherboard'], predicate=lambda m: m.socket == cpu.socket, index=idx)
            ram = _pick(pro_ram + mid_ram, pools['ram'], predicate=lambda r: r.ram_type == mobo.ram_type, index=idx)
            gpu = _pick(pro_gpu, pools['gpu'], index=idx)
            psu = _pick(pro_psu, pools['psu'], predicate=lambda p: (p.wattage or 0) >= (gpu.tdp or 300) + 250, index=idx)
            storage = _pick(pro_storage, pools['storage'], index=idx)
            pc_case = _pick(pro_case, pools['case'], predicate=lambda c: c.form_factor in [mobo.form_factor, 'ATX'], index=idx)
        items = [cpu, mobo, ram, gpu, storage, psu, pc_case]
        description = f'Готовая сборка "{title}" для сценария: {usage_class.lower()}. Подобрана по совместимости и бюджету.'
        _create_ready_build(title, purpose, usage_class, performance_level, description, idx - 1, items)

def seed_data():
    if User.query.first():
        return
    _seed_users()
    components = _build_components_from_photos()
    db.session.add_all(components)
    db.session.commit()
    _seed_ready_builds()
    db.session.commit()
