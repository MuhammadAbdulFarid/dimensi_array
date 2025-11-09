def tampilkan_array_multidimensi():
    
    
    data_karyawan = [
        [1001, "IT", 8000000], 
        [1002, "Keuangan", 7500000], 
        [1003, "Marketing", 6800000],
        [1004, "HRD", 7200000]
    ]
    
    print("--- Data Karyawan Perusahaan ---")
    print("ID   | Departemen | Gaji (Rp)")
    print("---------------------------------")

    
    for karyawan in data_karyawan:
        
        id_karyawan = karyawan[0]
        departemen = karyawan[1]
        gaji = karyawan[2]
        
        
        print(f"{id_karyawan:<4} | {departemen:<10} | {gaji:,.0f}")
        
    print("---------------------------------")
    
    
    gaji_karyawan_ketiga = data_karyawan[2][2]
    print(f"\nGaji Karyawan ID 1003 (Marketing) adalah: Rp{gaji_karyawan_ketiga:,.0f}")


tampilkan_array_multidimensi()