.PHONY: up down restart logs status shell update-module test clean help

help:
	@echo "Comandos disponíveis para Odoo ERP Escritórios de Arquitetura:"
	@echo "  make up             - Inicia os containers (Odoo + PostgreSQL) em segundo plano"
	@echo "  make down           - Para os containers"
	@echo "  make restart        - Reinicia os containers"
	@echo "  make logs           - Exibe os logs do Odoo em tempo real"
	@echo "  make status         - Exibe o status dos containers"
	@echo "  make shell          - Abre o shell bash no container do Odoo"
	@echo "  make update-module  - Atualiza o módulo arch_office_management no banco de dados"
	@echo "  make test           - Executa linter e validações de código (flake8)"

up:
	docker compose up -d

down:
	docker compose down

restart:
	docker compose restart

logs:
	docker compose logs -f web

status:
	docker compose ps

shell:
	docker compose exec web bash

update-module:
	docker compose exec web odoo -u arch_office_management -d arch_erp --stop-after-init

test:
	flake8 custom_addons/

clean:
	docker compose down -v
