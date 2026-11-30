# Odoo ERP — Escritórios de Arquitetura & Engenharia

Sistema integrado de gestão empresarial (ERP) construído sobre o ecossistema **Odoo** (versão 18/20), customizado especificamente para as demandas de **escritórios de arquitetura, urbanismo e design de interiores**.

O setup segue rigorosamente as diretrizes e boas práticas do [Guia Oficial de Setup do Odoo](https://www.odoo.com/documentation/20.0/developer/tutorials/setup_guide.html).

---

## 🏛️ Funcionalidades Especializadas de Arquitetura

O módulo customizado `arch_office_management` (`custom_addons/arch_office_management`) estende o Odoo para atender ao fluxo de trabalho de arquitetos:

1. **Gestão de Projetos por Fases Arquitetônicas**:
   - 1. Briefing & Levantamento Métrico/Topográfico
   - 2. Estudo Preliminar (EP)
   - 3. Anteprojeto (AP)
   - 4. Projeto Legal / Prefeitura (PL)
   - 5. Projeto Executivo & Detalhamento (PE)
   - 6. Compatibilização BIM & Complementares (MEP / Estrutural)
   - 7. Acompanhamento de Obra (AO)
2. **Controle Técnico de Pranchas e Entregáveis**:
   - Cadastro de pranchas por código e disciplina (ARQ-01, EST-02, HID-01).
   - Versionamento de revisões (R00, R01, R02...).
   - Escalas técnicas (1:20, 1:25, 1:50, 1:100, 1:200).
   - Status de aprovação: *Em Elaboração*, *Revisão Interna*, *Aprovação do Cliente*, *Liberado para Obra*, *As Built*.
3. **Apontamento de Horas Técnicas (Timesheets)**:
   - Registro de horas de arquitetos e estagiários por atividade (Concepção, Modelagem 3D, Detalhamento CAD, Reuniões, Visitas à Obra).
   - Integração com contabilidade analítica para cálculo de rentabilidade real por projeto (Honorários Cobrados vs. Custo da Hora Técnica).
4. **Metadados Arquitetônicos & Legais**:
   - Área de terreno e área construída em m².
   - Número do Registro de Responsabilidade Técnica (**RRT** / **ART**).
   - Acompanhamento de protocolo e aprovação na Prefeitura e órgãos reguladores.

---

## 🚀 Como Iniciar o Projeto

### Opção 1: Via Docker Compose (Recomendado para Desenvolvimento)

Esta opção inicializa o **Odoo** e o **PostgreSQL 16** em containers isolados, com volume sincronizado para recarregamento instantâneo do código (*hot-reload*).

1. Clone o repositório e configure as variáveis de ambiente:
   ```bash
   cp .env.example .env
   ```

2. Inicie os serviços:
   ```bash
   make up
   # ou: docker compose up -d
   ```

3. Acompanhe os logs da inicialização:
   ```bash
   make logs
   ```

4. Acesse a interface web no navegador:
   - **URL:** [http://localhost:8069](http://localhost:8069)
   - **Banco de dados padrão:** Criado no primeiro acesso ou configurado via wizard.
   - **Master Password:** Definido em `config/odoo.conf` (`admin_secret_master_key`).

---

### Opção 2: Execução Nativa via `odoo-bin` (Guia Oficial Odoo)

Conforme descrito no tutorial oficial:

1. Instale o PostgreSQL e crie o usuário de banco de dados:
   ```bash
   sudo -u postgres createuser -s $USER
   # ou: createuser -d -R -S odoo
   ```

2. Crie e ative um ambiente virtual Python (3.10+):
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

3. Execute o servidor Odoo apontando os caminhos dos addons:
   ```bash
   python3 odoo-bin --addons-path="addons/,custom_addons" -d arch_erp --dev=reload,xml,qweb
   ```

> **Dica do Guia Oficial**: Os argumentos `--limit-time-cpu=600` e `--limit-time-real=1200` estão configurados no arquivo `config/odoo.conf` para evitar que os workers encerrem a conexão durante sessões de depuração com `ipdb` ou `pdb`.

---

## 🛠️ Ativação do Modo Desenvolvedor (Developer Mode)

Para ter acesso total a ferramentas de inspeção de campos, views, modelos e exportação de dados:
1. Acesse o Odoo em `http://localhost:8069`.
2. Vá em **Configurações (Settings)**.
3. Role até o rodapé e clique em **Ativar o modo de desenvolvedor (Activate the developer mode)** (ou acesse a URL com o sufixo `?debug=1`, por exemplo: `http://localhost:8069/web?debug=1`).

---

## 📂 Estrutura do Repositório

```
odoo-erp-arquitetura/
├── .github/
│   └── workflows/
│       └── ci.yml               # Validação contínua (Lint / Flake8)
├── config/
│   └── odoo.conf                # Configurações do servidor Odoo
├── custom_addons/
│   └── arch_office_management/  # Módulo para Escritórios de Arquitetura
│       ├── __init__.py
│       ├── __manifest__.py      # Metadados e dependências
│       ├── data/
│       │   └── project_stage_data.xml # Fases arquitetônicas padrão
│       ├── models/
│       │   ├── __init__.py
│       │   ├── project.py       # Extensão de projetos
│       │   ├── project_drawing.py # Gestão de pranchas
│       │   └── timesheet.py     # Apontamento de horas
│       ├── security/
│       │   └── ir.model.access.csv # Permissões de acesso
│       └── views/
│           ├── menu_views.xml   # Menus de Arquitetura
│           ├── project_drawing_views.xml
│           └── project_views.xml
├── .env.example                 # Exemplo de variáveis de ambiente
├── .flake8                      # Regras de lint PEP8 do Odoo (E501, E301, E302 ignorados)
├── .gitignore
├── docker-compose.yml           # Orquestração de containers Odoo + PostgreSQL
├── Makefile                     # Comandos rápidos de gestão e deploy
├── README.md                    # Documentação do projeto
└── requirements.txt             # Dependências Python para execução nativa
```

---

## 🧪 Linters e Qualidade de Código

De acordo com as diretrizes da Odoo:
- **Python**: PEP8 ignorando `E501` (comprimento de linha), `E301` e `E302` (espaçamento de linhas).
  ```bash
  make test
  # ou: flake8 custom_addons/
  ```

---

## 📄 Licença
Este projeto está sob a licença [LGPL-3](https://www.gnu.org/licenses/lgpl-3.0.html).
