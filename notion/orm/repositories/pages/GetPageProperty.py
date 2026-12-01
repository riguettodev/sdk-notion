from pydantic import validate_call
from typing   import Dict, Any, Optional
from ....schemas.responses.errors.Error import Error       as _schmError
from ....client                         import get_client  as _get_client
from ...parsers.PageProperties import PageProperties as _PageProperties

class GetPageProperty:

    """
    # CUIDADO AO UTILIZAR!!
    ### [Bug Conhecido](https://community.latenode.com/t/notion-api-relation-property-showing-empty-array-despite-ui-showing-connected-pages/25780) na API do Notion impede retornos confiáveis em propriedades paginadas
    Ultimo teste : 2026-01-10

    Retorna `{<nome da propriedade>: <valor extraído>}`, `{}` se o valor for vazio, ou `None` se não houver dados.
    """

    _LIST_TYPES = ("title", "rich_text", "relation")

    def __init__(self) -> None:
        self._pageid   : str
        self._propname : str

    @validate_call
    def set_pageid(self,
        id : str
    ):
        self._pageid = id
        return self

    @validate_call
    def set_propname(self,
        name : str
    ):
        self._propname = name
        return self

    async def call(self,
        raw_response : bool = False
    ) -> Optional[Dict[str, Any]]:

        client = _get_client()

        getprop = await client.pages.get_property(
            page_id       = self._pageid,
            property_name = self._propname
        )

        if getprop['object'] == 'error':
            error = _schmError(**getprop)
            raise KeyError(error.__dict__)

        prop_data = getprop.get("results")
        if getprop.get("object") == "property_item":
            prop_data = [getprop]
        if not prop_data:
            return None

        if raw_response:
            return prop_data[0]

        # Em respostas paginadas (`object == "list"`), title / rich_text / relation vêm
        # fragmentados em `results`, um `property_item` por segmento/relação, cada um com
        # o valor como objeto único: junta tudo numa lista antes de extrair
        prop_type = prop_data[0].get("type")
        if getprop.get("object") == "list" and prop_type in self._LIST_TYPES:
            prop = {
                "type"    : prop_type,
                prop_type : [item[prop_type] for item in prop_data]
            }
        else:
            prop = prop_data[0]

        value = _PageProperties.extract(prop)
        if value is None:
            return {}

        # `property_item` não traz o nome da propriedade, só o ID (ex.: "title"),
        # então o resultado é indexado pelo nome solicitado em `set_propname`
        return {self._propname: value}
    