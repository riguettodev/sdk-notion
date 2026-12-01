from typing       import Optional, List
from urllib.parse import unquote
from pydantic     import validate_call
from ....client               import get_client  as _get_client
from ....schemas.orm.database import Schemas     as _schm
from ....schemas.responses    import Schemas     as _schmResponses
from ...common.QueryFilter    import QueryFilter as _Filter, _NotionFilter
from ...parsers.PageProperties import PageProperties as _PageProperties

class SearchPageProperty:

    """
    # CUIDADO AO UTILIZAR!!
    ### [Bug Conhecido](https://community.latenode.com/t/notion-api-relation-property-showing-empty-array-despite-ui-showing-connected-pages/25780) na API do Notion impede retornos confiáveis em propriedades paginadas
    Ultimo teste : 2026-01-10

    Busca as páginas da database (opcionalmente filtradas) retornando apenas uma propriedade de cada.
    """

    def __init__(self, database_id : str) -> None:
        self._database_id = database_id
        self.filter = _Filter
        self._filter_obj : Optional[_NotionFilter] = None
        self._property   : Optional[str] = None

    @validate_call
    def set_property(self,
        name : str
    ):
        "Define a propriedade a ser retornada de cada página (nome ou ID)"
        self._property = name
        return self

    def set_filter(self,
        filter_obj : _NotionFilter
    ):
        "Define o filtro a ser usado na query"
        self._filter_obj = filter_obj
        return self

    async def call(self,
        raw_response : bool = False
    ) -> List[_schm.SearchPageProperty]:

        if not self._property:
            raise TypeError("Property is not defined")

        payload = {}
        if self._filter_obj:
            payload["filter"] = self._filter_obj.to_dict()

        client = _get_client()

        query = await client.databases.query_property(
            database_id = self._database_id,
            property_id = self._property,
            json_data   = payload
        )

        if query['object'] == 'error':
            error = _schmResponses.errors.Error(**query)
            raise KeyError(error.__dict__)

        # `properties` vem indexado pelo nome, e cada propriedade traz seu ID (URL-encoded):
        # busca pelos dois em vez de assumir que a resposta tem só a propriedade pedida
        target = unquote(self._property)

        result = []
        for page in query["results"]:

            prop_value = None
            for prop_name, prop_data in (page.get("properties") or {}).items():
                if target in (prop_name, unquote(prop_data.get("id", ""))):
                    prop_value = prop_data if raw_response else _PageProperties.extract(prop_data)
                    break

            result.append(
                _schm.SearchPageProperty(
                    page_id    = page["id"],
                    prop_value = prop_value
                )
            )

        return result
