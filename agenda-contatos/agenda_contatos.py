# Agenda de Contatos com arquivo JSON
# Autor: Miguel Baldon
# GitHub: github.com/Baldonnnnn

import json
import os

ARQUIVO = "contatos.json"


def carregar_contatos():
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def salvar_contatos(contatos):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(contatos, f, ensure_ascii=False, indent=2)


def adicionar_contato(contatos):
    print("\n--- ADICIONAR CONTATO ---")
    nome = input("Nome: ").strip()
    telefone = input("Telefone: ").strip()
    email = input("E-mail: ").strip()
    grupo = input("Grupo (Família/Trabalho/Amigos): ").strip()

    contato = {"nome": nome, "telefone": telefone, "email": email, "grupo": grupo}
    contatos.append(contato)
    salvar_contatos(contatos)
    print(f"✅ {nome} adicionado com sucesso!")


def listar_contatos(contatos):
    if not contatos:
        print("\n❌ Nenhum contato cadastrado.")
        return
    print(f"\n{'=' * 45}")
    print(f"  Total: {len(contatos)} contatos")
    print(f"{'=' * 45}")
    for i, c in enumerate(contatos, 1):
        print(f"  {i}. {c['nome']}")
        print(f"     📞 {c['telefone']} | ✉️  {c['email']}")
        print(f"     🏷️  {c.get('grupo', 'Sem grupo')}")
        print()


def buscar_contato(contatos):
    termo = input("\nBuscar por nome: ").strip().lower()
    encontrados = [c for c in contatos if termo in c["nome"].lower()]
    if not encontrados:
        print("❌ Nenhum contato encontrado.")
    else:
        print(f"\n✅ {len(encontrados)} contato(s) encontrado(s):")
        for c in encontrados:
            print(f"  - {c['nome']} | {c['telefone']} | {c['email']}")


def remover_contato(contatos):
    listar_contatos(contatos)
    try:
        idx = int(input("Número do contato para remover: ")) - 1
        if 0 <= idx < len(contatos):
            removido = contatos.pop(idx)
            salvar_contatos(contatos)
            print(f"✅ {removido['nome']} removido!")
        else:
            print("❌ Número inválido!")
    except ValueError:
        print("❌ Digite um número!")


def main():
    contatos = carregar_contatos()

    while True:
        print("\n" + "=" * 40)
        print("        AGENDA DE CONTATOS")
        print("=" * 40)
        print("  1. Adicionar contato")
        print("  2. Listar contatos")
        print("  3. Buscar contato")
        print("  4. Remover contato")
        print("  5. Sair")
        print("=" * 40)

        opcao = input("Escolha: ")

        if opcao == "1": adicionar_contato(contatos)
        elif opcao == "2": listar_contatos(contatos)
        elif opcao == "3": buscar_contato(contatos)
        elif opcao == "4": remover_contato(contatos)
        elif opcao == "5":
            print("\nAté logo!")
            break
        else:
            print("❌ Opção inválida!")


if __name__ == "__main__":
    main()
