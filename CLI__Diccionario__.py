import re
import json
import requests
from bs4 import BeautifulSoup
from datetime import datetime

banner = """
                                               ..                                                   
                                               BB                                                   
                                               qX7                                                  
                                          . r:MD7B:rr..                                             
                                        7.B7i7B..7Bi7v7Yiv .                                        
                                  .YvsB.:I:.:I1 . B:.Yvr1Lu5IJ.                                     
                                 :ZEr.1q:IgLPQd r:DivgQYi:Q. UK.                                    
                                 rbBBBBBBuBBBBBRL7vPPB7 XMDBjPj:                                    
                                 2.I  :QsY2rig RQ vP PB.7EZgqZv                                     
                                  .SKBv . :.URPdPgRBB:v7P2uQ..                                      
                                   . :r177rYi7gr:bssUBBBB.                                          
                                       .BgB.  BrSB.  JEQj                                           
                                        XDquKRMBBDBBBBBQ                                            
                                        .KBBBgXvI.r5BBBXZ     .:i:i                                 
                               X2ii      .XqiLJ::irr7:u2BPiiSvYv7YBb                                
                             rBB2..iB .BQsBR1Rr    1UJIBBDBBM.JPq1ir5Y                              
                           7ZY   M:dSIrBBMMQS.      7RqZBBBBQ:Qr1 .:.E5:                            
                         UQP:.7i:BXgLQQMUYvLLiiirYgEv.7PSr:YBUQqr5Yd7.vQJ                           
                        XM .   1BPUBB2KvBgi.ruj2KMgssXj:.:.:U5IBBQ 7Jrsv:Q                          
                        B  .BYu5YX:.sj:...PgMqY7..i777KU:   ri:IBRs:7Br  Bi                         
                        isiLBiPv22.rgP   rMIr.   27 rr:rr7   gQK7RBbsZr.ri                          
                            :gB7BQu1R  :dQ: Y. .7gY.57 .7:j:.BZrr.rBBBv:P                           
                         Br  BQ2BR1ZS rZj   .5ZgYrLXXJ .bS.rMBqv:qvPB5.QBr                          
                         Qr7iXBP7::5ZM7i7S.IKX:     :dZM  Ev.Bg2  L7BrX .E                          
                         E.Mu:72ii:qbKJ. rSPs   Bu    Y571i..:BU7 BDPQU:.g                          
                        :XBXBSBI:i1PSJ :uvJr  rBQB.vBQJvq7 .EiEbYi bXBdL1Bg                         
                       dB uBBBJ.72PSK. .USv 7 rIq5BDqqS 2P.r77rBSP:.iBBBi:Br                        
                      ZQ::jQ1:.iI2qrYPsiJU 7Suq 2iv J K iqr.::7gEE2r.iji  ZB                        
                      B:.iiiiUJLK5Brr  Xj: M BU 2B r:YL  ES.  v7BPgBPLr7SvLBi                       
                     .M5Y777jqYvQBQLv:i7X. ji2PBBBPDiB   Iu:vJ2.q7vYK2g17gMBL                       
                     :QZqP75jPqKSiiur7v7P i .i.rr7r.Yg :7:g7.7I:i ....   BXBJ                       
                     .Pr7S:rr..  1sK7  sQ uB.:K    :B:BBYig.i Lir   ..:. DrBI                       
                      u Iv:i.:...BLMv.riq:.PMjj    .B BiPK7.B.7iqvLUSqPq11rMs                       
                      1sZBr:ii::..jBULu:Yv:QEBu 2J .B 7 Bjr.: vIgSQBggEgbSrK7                       
                      .BdZbggBBBSr.LIi.12sQYvB: sgB 1.qB57.P7iYguQrr. vB5KEB                        
                       7BQ    ..1gdqB:r:ZvSX Bq P 1iBBBgU2. .bPUR. Z. rr  q5                        
                        :Bs: iI U.YBQP:Y :Ibr BrL :BBBPv:77iJsSXSJQ.S2Xq. P                         
                       . LBb:.EQ2: 1ggDU7  XbSPBD RBM1KKi .j7B7EMiqrq2KvuX:                         
                       .DXJdBgRB..r BrBvIL.r  :rrP7i.  :DUvrgBuv1rBMvY25gZ                          
                         .rrvEBBXrr BvZ :LIi    RB.    .r:i:2 BrKSBBQEBv7                           
                            . qgBBU.i:BirSqr7v::gBr.ivYrLgrd1 uQqBBQRi.                             
                              :.iBBBv 727UvDs7L7::rr7YJ27qii2LqBLY:jv.                              
                               7u7vdBgKB s. .iis. .J7r.i ri.QBQIS1rsPS                              
                               .s77v1BBgQg     iB P.  r.SE RBBgQSQr.                                
                                   gv. .QI: vi:igBB  2j7IBQJqJvSJv                                  
                                    .ivBBBjUv7: gSsQLXRBBBBZ1si:.                                   
                                         BBBBBLqMdI1DBBB7                                           
                                          jBBqBBj7 r7Ps                                             
"""

print(banner)

def buscar_palabra(palabra):
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
        "Accept-Language": "en-US,en;q=0.9"
    }
    respuesta = requests.get(f"https://dle.rae.es/{palabra}", headers=headers)
    return BeautifulSoup(respuesta.text, 'html.parser')


def parsear_definiciones(sopa):
    resultado = {}

    titulo = sopa.title
    if not titulo or not titulo.string:
        return None

    resultado['titulo'] = titulo.string.strip()

    etim_div = sopa.find('div', class_=lambda c: c and 'c-text-intro' in c)
    if etim_div:
        for abbr in etim_div.find_all('abbr'):
            abbr.replace_with(abbr.get_text())
        resultado['etimologia'] = etim_div.get_text(separator='').strip()

    definiciones = []
    definiciones_ol = sopa.find('ol')
    if definiciones_ol:
        for i, definicion in enumerate(definiciones_ol.find_all('li', recursive=False), 1):
            for sup in definicion.find_all('sup'):
                sup.decompose()

            sin_text = None
            footer = definicion.find('div', class_='c-definitions__item-footer')
            if footer:
                word_list_div = footer.find('div', class_='c-word-list')
                if word_list_div:
                    items_ul = word_list_div.find('ul', class_='c-word-list__items')
                    if items_ul:
                        sinonimos = [
                            span.get_text(strip=True)
                            for span in items_ul.find_all('span', class_='sin')
                        ]
                        if sinonimos:
                            sin_text = "Sinónimos: " + ", ".join(sinonimos)
                footer.decompose()

            raw_text = definicion.get_text(separator=' ')
            cleaned = re.sub(r'\s+([.,;:!?])', r'\1', raw_text)
            cleaned = re.sub(r'\s+', ' ', cleaned).strip()
            cleaned = re.sub(r'^\d+\.\s*', '', cleaned)

            definiciones.append({'numero': i, 'texto': cleaned, 'sinonimos': sin_text})

    if not definiciones:
        return None

    resultado['definiciones'] = definiciones
    return resultado


def imprimir_resultado(resultado):
    print('\n', resultado['titulo'], '\n')

    if 'etimologia' in resultado:
        print(resultado['etimologia'], '\n')

    for definicion in resultado['definiciones']:
        print(f"{definicion['numero']}. {definicion['texto']}")
        if definicion['sinonimos']:
            print(f"   {definicion['sinonimos']}")
        print()


def exportar_txt(sesion):
    fecha = datetime.now().strftime("%d-%m-%Y %H-%M-%S")
    nombre = f"Búsquedas - {fecha}.txt"
    with open(nombre, 'w', encoding='utf-8') as f:
        for palabra, resultado in sesion.items():
            f.write(f"{resultado['titulo']}\n\n")
            if 'etimologia' in resultado:
                f.write(f"{resultado['etimologia']}\n\n")
            for definicion in resultado['definiciones']:
                f.write(f"{definicion['numero']}. {definicion['texto']}\n")
                if definicion['sinonimos']:
                    f.write(f"   {definicion['sinonimos']}\n")
                f.write('\n')
            f.write('=' * 60 + '\n\n')
    print(f"[ * ] Exportado como {nombre}")


def exportar_json(sesion):
    fecha = datetime.now().strftime("%d-%m-%Y %H-%M-%S")
    nombre = f"Búsquedas - {fecha}.json"
    with open(nombre, 'w', encoding='utf-8') as f:
        json.dump(sesion, f, ensure_ascii=False, indent=4)
    print(f"[ * ] Exportado como {nombre}")


def preguntar_exportar(sesion):
    if not sesion:
        return

    print(f"\n[ * ] Palabras buscadas en esta sesión: {', '.join(sesion.keys())}")
    print("[ * ] ¿Exportar resultados?")
    print("      1. TXT")
    print("      2. JSON")
    print("      3. Ambos")
    print("      4. No exportar")

    try:
        opcion = input("\n[ * ] Opción: ").strip()
        if opcion == '1':
            exportar_txt(sesion)
        elif opcion == '2':
            exportar_json(sesion)
        elif opcion == '3':
            exportar_txt(sesion)
            exportar_json(sesion)
    except KeyboardInterrupt:
        print("\n[ ! ] Saliendo sin exportar...")


def main():
    sesion = {}

    while True:
        try:
            palabra = input("\n                                                               [ Presionar CTRL + C para salir ]\n[ * ] Introduce una palabra: ").strip()

            sopa = buscar_palabra(palabra)
            resultado = parsear_definiciones(sopa)

            if not resultado:
                print("\n[ * ] No se encontraron definiciones o la palabra no existe.")
                continue

            sesion[palabra] = resultado
            imprimir_resultado(resultado)

        except KeyboardInterrupt:
            print("\n\n[ ! ] Saliendo...")
            preguntar_exportar(sesion)
            break
        except Exception as e:
            print(f"[ ! ] Error: {e}")


main()
# MATABURROS