def simulacija_casovnika():
    d1, d2, d3 = 2, 4, 5
    
    trajanje_prenosa_P1_P2 = 2
    trajanje_prenosa_P2_P3 = 2
    obrada_P2_m1 = 3
    obrada_P3_m2 = 2
    obrada_P2_odgovor = 3

    print(" Slucaj 1: BEZ ALGORITMA (Nema sinhrone korekcije)")
    
    P1_slanje_m1 = 2
    print(f"[P1] Salje m1 na lokalnom vremenu: {P1_slanje_m1}")
    
    P2_prijem_m1 = 0 + (P1_slanje_m1 // d1 + trajanje_prenosa_P1_P2) * d2 
    P2_slanje_m2 = P2_prijem_m1 + (obrada_P2_m1 * d2)                    

    P3_prijem_m2 = 0 + ((P2_slanje_m2 // d2) + trajanje_prenosa_P2_P3) * d3 
    P3_slanje_odgovora = P3_prijem_m2 + (obrada_P3_m2 * d3)                 
    
    P2_prijem_odgovora = 0 + ((P3_slanje_odgovora // d3) + trajanje_prenosa_P2_P3) * d2 
    P2_prosledjuje_m4 = P2_prijem_odgovora + (obrada_P2_odgovor * d2)                  
    
    P1_prijem_m4 = 0 + ((P2_prosledjuje_m4 // d2) + trajanje_prenosa_P1_P2) * d1       
    
    print(f"Poruka m4 stize na P1 u vremenu: {P1_prijem_m4}")

    print(" Slucaj 2: LAMPORTOV ALGORITAM (L = max(L, T_poruke) + d)")
    
    L1, L2, L3 = 0, 0, 0
    
    L1 = 2
    T_m1 = L1 
    print(f"[P1] Salje m1 sa timestampom: {T_m1}")
    
    L2_pre_prijema = 0 + 3 * d2 
    L2 = max(L2_pre_prijema, T_m1) + d2 
    print(f"[P2] Primio m1. Sat azuriran na: {L2}")
    
    L2 = L2 + (obrada_P2_m1 * d2)
    T_m2 = L2 
    print(f"[P2] Salje m2 sa timestampom: {T_m2}")
    
    L3_pre_prijema = 8 * d3 
    L3 = max(L3_pre_prijema, T_m2) + d3
    print(f"[P3] Primio m2. Sat azuriran na: {L3}")
    
    L3 = L3 + (obrada_P3_m2 * d3)
    T_m3 = L3 
    print(f"[P3] Salje odgovor sa timestampom: {T_m3}")
    
    L2 = max(L2, T_m3) + d2
    print(f"[P2] Primio odgovor od P3. Sat azuriran na: {L2}")
    
    L2 = L2 + (obrada_P2_odgovor * d2)
    T_m4 = L2
    print(f"[P2] Prosledjuje m4 ka P1 sa timestampom: {T_m4}")
    

    L1 = max(L1, T_m4) + d1
    print(f"[P1] KONACNO: Poruka m4 stigla na P1 u Lamportovom vremenu: {L1}")

if __name__ == "__main__":
    simulacija_casovnika()