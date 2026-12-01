# Changelog

Todas as mudanças notáveis neste projeto serão documentadas neste arquivo.

O formato é baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.0.0/),
e este projeto adere ao [Semantic Versioning](https://semver.org/lang/pt-BR/).

## [Unreleased]

## [0.2.0] - 2026-12-01

### Added

- Request `get` em `client.blocks` para buscar um bloco pelo ID
- Schemas `Block`, `BlockList` e `Toggle` em `schemas.responses.blocks`, início da compatibilidade com Page Blocks
- Field `page_id` no schema `Parent`
- Referências de `blocks`, `misc` e `properties` em `notion.types.responses`

### Changed

- **Breaking:** parâmetro de `client.blocks.get_children` renomeado de `page_id` para `block_id`, já que o endpoint aceita páginas e blocos
- **Breaking:** schema `Parent` movido de `schemas.responses.pages` para `schemas.responses.misc` (e de `notion.types.responses.pages` para `notion.types.responses.misc`)
- Pasta `properties` movida de `schemas.responses.pages` para `schemas.responses`
- **Breaking:** `client.databases.query_propriety(database_id, propriety_type, ...)` renomeado para `query_property(database_id, property_id, ...)`, corrigindo erro de digitação; o parâmetro é o ID da propriedade repassado ao `filter_properties`
- Pasta `orm.extrators` renomeada para `orm.extractors`, corrigindo erro de digitação
- **Breaking:** `SearchPageProperty.set_filter(property_type, filter_obj)` dividido em `set_property(name)`, com o nome ou ID da propriedade a retornar, e `set_filter(filter_obj)`, agora opcional

### Fixed

- `GetPageProperty` indexava o retorno pelo ID da propriedade (ex.: `{"title": ...}`) em vez do nome informado em `set_propname`; agora retorna `{"Name": ...}`
- `GetPageProperty` usava só o primeiro item de respostas paginadas, truncando títulos com mais de um segmento e quebrando `rich_text` / `relation` com `TypeError`
- `SearchPageProperty` enviava o tipo da propriedade (ex.: `"number"`) no `filter_properties`, que espera nome ou ID; só funcionava com `"title"`
- `SearchPageProperty` com `raw_response` invertido: o padrão devolvia o objeto cru do Notion e `raw_response=True` o valor extraído
- `SearchPageProperty` assumia a primeira propriedade da resposta; agora localiza a propriedade pedida pelo nome ou ID

### Removed

- Pasta `.examples` de `orm.repositories.pages`

## [0.1.0-beta] - 2026-01-23

### Added

- Sistema de autenticação com suporte a múltiplas versões da API (`legacy` e `data_sources`)
- Client HTTP para endpoints `pages`, `databases` e `blocks`
- Sistema ORM declarativo com `NotionDatabase` para mapeamento de schemas
- Registry global de databases com `DatabaseRegistry`
- Container pattern para organização de databases (`DatabasesContainer`)
- Repositories para `pages` e `databases` com fluent interface
- Query builders (`QueryFilter` e `QuerySort`)
- Property extractors e parsers automáticos
- Schemas Pydantic para todas as respostas da API
- Suporte a Generic Types para autocomplete perfeito
- Computed fields e validators customizados
- Configuração global de timezone via `ORMConfig`
- Singleton pattern para Client configurável
- Transformers customizáveis para processamento de propriedades

### Notes

- Primeira release beta do projeto
- Documentação completa em desenvolvimento
- Alguns tipos de propriedades ainda não suportados

[0.2.0]: https://github.com/riguettodev/sdk-notion/releases/tag/v0.2.0
[0.1.0-beta]: https://github.com/riguettodev/sdk-notion/releases/tag/v0.1.0-beta
