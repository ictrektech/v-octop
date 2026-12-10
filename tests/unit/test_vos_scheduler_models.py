import json
from unittest.mock import Mock

from octop.infra.vos import repair_scheduler_providers, unique_scheduler_models


def test_scheduler_duplicate_import_keeps_model_order_and_modalities() -> None:
    models = [
        {"id": "relay/model", "name": "Primary", "input": ["text"]},
        {"id": "local/other", "input": ["text"]},
        {"id": "relay/model", "name": "Secondary", "input": ["text", "image"]},
    ]

    assert unique_scheduler_models(models) == [
        {"id": "relay/model", "name": "Primary", "input": ["text", "image"]},
        {"id": "local/other", "input": ["text"]},
    ]
    assert models[0]["input"] == ["text"]


def test_repair_scheduler_providers_preserves_other_provider_rows() -> None:
    endpoint = "http://127.0.0.1:8080/__va/scheduler/v1"
    source = [{"id": "relay/model"}, {"id": "relay/model"}]
    owned = Mock(id=1, base_url=endpoint)
    owned.get_models.return_value = source
    unrelated = Mock(id=2, base_url="https://example.com/v1")
    repo = Mock()
    repo.get_by_name.side_effect = {
        "vos-openai-completions": owned,
        "vos-openai-responses": unrelated,
    }.get

    repair_scheduler_providers(repo, endpoint)

    repo.update.assert_called_once_with(1, models_json=json.dumps([{"id": "relay/model"}]))
    unrelated.get_models.assert_not_called()
