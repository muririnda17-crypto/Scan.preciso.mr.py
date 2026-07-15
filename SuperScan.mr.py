#!/usr/bin/env python3

# ==========================================================
#                 SCANNER.MURILOSS PRO
#          ULTRA MOBILE DIAGNOSTIC SYSTEM
#
#              TERMUX PYTHON EDITION
#              PRECISION REPORT MODE
#
#              PARTE 1/2
# ==========================================================


# ==========================================================
# IMPORTAÇÕES
# ==========================================================

import os
import json
import time
import platform
import subprocess

from datetime import datetime



# ==========================================================
# CONFIGURAÇÕES
# ==========================================================

SCANNER_NAME = "SCANNER.MURILOSS"

VERSION = "PRO PRECISION 3.0"


START_TIME = datetime.now()



REPORT = {

    "scanner": SCANNER_NAME,

    "version": VERSION,

    "inicio": str(START_TIME),

    "permissoes": {},

    "modulos": {},

    "resumo": {}

}



# ==========================================================
# CORES DO TERMINAL
# ==========================================================

RESET = "\033[0m"

GREEN = "\033[92m"

RED = "\033[91m"

YELLOW = "\033[93m"

CYAN = "\033[96m"

BLUE = "\033[94m"

WHITE = "\033[97m"



# ==========================================================
# INTERFACE VISUAL
# ==========================================================


def clear():

    os.system("clear")



def linha():

    print(

        BLUE +

        "=" * 70 +

        RESET

    )



def titulo(texto):

    linha()

    print(

        CYAN +

        texto.center(70) +

        RESET

    )

    linha()



def ok():

    return GREEN + "✓" + RESET



def erro():

    return RED + "✗" + RESET



def aviso():

    return YELLOW + "⚠" + RESET



# ==========================================================
# BARRA DE PROGRESSO
# ==========================================================


def loading(texto):


    print()

    print(

        CYAN +

        texto +

        RESET

    )


    total = 40


    for i in range(total + 1):


        barra = (

            "█" * i

            +

            "-" * (total-i)

        )


        porcentagem = int(

            (i / total) * 100

        )


        print(

            f"\r[{barra}] {porcentagem}%",

            end=""

        )


        time.sleep(0.03)


    print()



# ==========================================================
# EXECUTOR SEGURO
# ==========================================================


def command(cmd):


    try:


        resultado = subprocess.check_output(

            cmd,

            shell=True,

            stderr=subprocess.DEVNULL,

            text=True

        )


        if resultado.strip():

            return resultado.strip()


        return "Não disponível"



    except:


        return "Não disponível"



# ==========================================================
# SISTEMA DE PERMISSÕES
# ==========================================================


def permission_system():


    titulo(

        "AUTORIZAÇÃO DO SCANNER"

    )


    print(

        """

O scanner irá analisar somente informações
disponíveis no próprio aparelho.

Módulos:

[1] Sistema
[2] Hardware
[3] Rede
[4] VPN e Proxy
[5] Aplicativos
[6] Arquivos públicos

Digite SIM para autorizar.

        """

    )


    resposta = input(

        "Autorizar análise? (SIM/NAO): "

    )


    autorizado = (

        resposta.lower()

        ==

        "sim"

    )


    REPORT["permissoes"] = {


        "usuario_autorizou":

        autorizado,


        "data":

        str(datetime.now())

    }



    return autorizado



# ==========================================================
# SALVAR RESULTADOS
# ==========================================================


def save_module(nome, dados):


    REPORT["modulos"][nome] = dados



# ==========================================================
# BANNER
# ==========================================================


def banner():


    clear()


    titulo(

        "SCANNER.MURILOSS"

    )


    print(

        WHITE +

        """

        ULTRA MOBILE DIAGNOSTIC SYSTEM

             PRECISION REPORT MODE

        """

        +

        RESET

    )


    print(

        "Versão:",

        VERSION

    )


    print(

        "Início:",

        START_TIME

    )


    linha()



# ==========================================================
# MÓDULO 01
# INFORMAÇÕES DO SISTEMA
# ==========================================================


def system_scan():


    loading(

        "Coletando informações do sistema..."

    )


    dados = {


        "Fabricante":

        command(

            "getprop ro.product.manufacturer"

        ),



        "Modelo":

        command(

            "getprop ro.product.model"

        ),



        "Android":

        command(

            "getprop ro.build.version.release"

        ),



        "API Android":

        command(

            "getprop ro.build.version.sdk"

        ),



        "Arquitetura":

        platform.machine(),



        "Kernel":

        command(

            "uname -a"

        )

    }



    save_module(

        "Sistema",

        dados

    )


    print(

        ok(),

        "Sistema analisado"

    )



# ==========================================================
# MÓDULO 02
# HARDWARE
# ==========================================================


def hardware_scan():


    loading(

        "Analisando hardware..."

    )


    dados = {


        "CPU":

        command(

            "cat /proc/cpuinfo | head -30"

        ),



        "Memória RAM":

        command(

            "cat /proc/meminfo | head -20"

        ),



        "Tempo ligado":

        command(

            "uptime"

        )

    }



    save_module(

        "Hardware",

        dados

    )


    print(

        ok(),

        "Hardware analisado"

    )



# ==========================================================
# CONTINUA NA PARTE 2/2
# ==========================================================
# ==========================================================
#                 SCANNER.MURILOSS PRO
#          ULTRA MOBILE DIAGNOSTIC SYSTEM
#
#              PARTE 2/2 - CONTINUAÇÃO
# ==========================================================



# ==========================================================
# MÓDULO 03
# ARMAZENAMENTO
# ==========================================================


def storage_scan():


    loading(

        "Analisando armazenamento..."

    )


    dados = {


        "Espaço disponível":

        command(

            "df -h"

        ),



        "Arquivos públicos":

        command(

            "ls -la ~/storage/shared 2>/dev/null"

        ),



        "Diretório atual":

        command(

            "pwd"

        )

    }


    save_module(

        "Armazenamento",

        dados

    )


    print(

        ok(),

        "Armazenamento analisado"

    )



# ==========================================================
# MÓDULO 04
# REDE
# ==========================================================


def network_scan():


    loading(

        "Analisando rede..."

    )


    dados = {


        "Interfaces":

        command(

            "ip addr"

        ),



        "Rotas":

        command(

            "ip route"

        ),



        "DNS":

        command(

            "getprop | grep dns"

        ),



        "Conectividade":

        command(

            "ping -c 1 8.8.8.8"

        )

    }



    save_module(

        "Rede",

        dados

    )


    print(

        ok(),

        "Rede analisada"

    )



# ==========================================================
# MÓDULO 05
# VPN E PROXY - ANÁLISE PRECISA
# ==========================================================


def vpn_proxy_scan():


    loading(

        "Verificando VPN e Proxy..."

    )


    interfaces = command(

        "ip addr"

    )


    proxy = command(

        "getprop | grep proxy"

    )



    # VPN somente quando existe evidência encontrada

    if (

        "tun"

        in

        interfaces.lower()

        or

        "vpn"

        in

        interfaces.lower()

    ):


        vpn_status = "DETECTADO"



        vpn_info = (

            "Interface relacionada a VPN encontrada."

        )


    else:


        vpn_status = "NÃO DETECTADO"



        vpn_info = (

            "Nenhuma interface VPN confirmada."

        )



    # Proxy somente quando existe configuração

    if (

        proxy != "Não disponível"

        and

        proxy.strip()

    ):


        proxy_status = "DETECTADO"



        proxy_info = (

            "Configuração de proxy encontrada."

        )


    else:


        proxy_status = "NÃO DETECTADO"



        proxy_info = (

            "Nenhuma configuração de proxy encontrada."

        )



    dados = {


        "VPN": {


            "Resultado":

            vpn_status,


            "Explicação":

            vpn_info

        },



        "Proxy": {


            "Resultado":

            proxy_status,


            "Explicação":

            proxy_info

        },



        "Dados coletados": {


            "Rede":

            interfaces,


            "Proxy":

            proxy

        }

    }



    save_module(

        "VPN e Proxy",

        dados

    )


    print(

        ok(),

        "VPN e Proxy analisados"

    )



# ==========================================================
# MÓDULO 06
# APLICATIVOS
# ==========================================================


def apps_scan():


    loading(

        "Analisando aplicativos disponíveis..."

    )


    dados = {


        "Pacotes instalados":

        command(

            "pm list packages"

        ),



        "Observação":

        "Análise baseada somente em informações públicas disponíveis."

    }



    save_module(

        "Aplicativos",

        dados

    )


    print(

        ok(),

        "Aplicativos analisados"

    )



# ==========================================================
# RELATÓRIO PROFISSIONAL
# ==========================================================


def generate_report():


    linha()


    print(

        CYAN +

        "RELATÓRIO COMPLETO"

        +

        RESET

    )


    linha()



    print(

        "Scanner:",

        REPORT["scanner"]

    )


    print(

        "Versão:",

        REPORT["version"]

    )


    print()



    print(

        WHITE +

        "PERMISSÕES"

        +

        RESET

    )


    print(

        REPORT["permissoes"]

    )



    linha()



    for modulo, dados in REPORT["modulos"].items():


        print()


        print(

            CYAN +

            "[",

            modulo,

            "]"

            +

            RESET

        )


        print(

            "-" * 60

        )



        if isinstance(dados, dict):


            for chave, valor in dados.items():


                print()

                print(

                    chave,

                    ":"

                )


                print(

                    valor

                )



        else:


            print(dados)



        print(

            "-" * 60

        )



    print()


    linha()


    print(

        GREEN +

        "✓ DIAGNÓSTICO FINALIZADO"

        +

        RESET

    )


    linha()



# ==========================================================
# SALVAR RELATÓRIO
# ==========================================================


def save_report():


    arquivo = (

        "MuriloSS_Report_"

        +

        datetime.now()

        .strftime(

            "%Y%m%d_%H%M%S"

        )

        +

        ".json"

    )


    with open(

        arquivo,

        "w",

        encoding="utf-8"

    ) as f:


        json.dump(

            REPORT,

            f,

            indent=4,

            ensure_ascii=False

        )



    print(

        ok(),

        "Relatório criado:",

        arquivo

    )



# ==========================================================
# EXECUÇÃO PRINCIPAL
# ==========================================================


def main():


    banner()


    if permission_system():


        system_scan()


        hardware_scan()


        storage_scan()


        network_scan()


        vpn_proxy_scan()


        apps_scan()


        generate_report()


        save_report()



    else:


        print(

            aviso(),

            "Usuário não autorizou a análise."

        )



# ==========================================================
# START
# ==========================================================


if __name__ == "__main__":


    main()



# ==========================================================
#              FIM DO SCANNER.MURILOSS PRO
# ==========================================================