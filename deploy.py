#!/usr/bin/env python3
import argparse
import os
import subprocess
import sys

REQUIRED_ENV = ["SUPABASE_URL", "SUPABASE_SERVICE_ROLE_KEY"]


def read_env_file(path):
    if not os.path.isfile(path):
        return {}
    env = {}
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            env[key.strip()] = value.strip()
    return env


def verify_env(path):
    env = read_env_file(path)
    missing = [key for key in REQUIRED_ENV if not env.get(key)]
    if missing:
        print("Atenção: faltam variáveis obrigatórias no arquivo .env:")
        for key in missing:
            print(f"  - {key}")
        print("Preencha essas variáveis antes de tentar fazer deploy.")
        return False
    return True


def run_command(cmd):
    print("Executando:", " ".join(cmd))
    try:
        subprocess.run(cmd, check=True)
    except subprocess.CalledProcessError as exc:
        print(f"Erro ao executar: {exc}")
        sys.exit(1)


def deploy_railway():
    if not verify_env(".env"):
        sys.exit(1)

    print("Verificando Railway CLI...")
    try:
        run_command(["railway", "--version"])
    except FileNotFoundError:
        print("Railway CLI não encontrada. Instale em https://railway.app/cli e faça login com `railway login`.")
        sys.exit(1)

    print("Iniciando deploy no Railway...")
    run_command(["railway", "up", "--detach"])
    print("Deploy enviado. Verifique o link público no painel Railway ou use `railway status`.")


def main():
    parser = argparse.ArgumentParser(description="Deploy helper para o backend CNPJ Smart IA")
    parser.add_argument("--service", choices=["railway"], default="railway", help="Serviço de hospedagem alvo")
    args = parser.parse_args()

    if args.service == "railway":
        deploy_railway()


if __name__ == "__main__":
    main()
