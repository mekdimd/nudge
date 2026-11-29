from nudge import config


def test_installed_config_reads_working_directory_env(tmp_path, monkeypatch):
    settings = tmp_path / '.env'
    settings.write_text('TYPESAFE_API_KEY=local-key\nWAKE_WORD=models/custom.onnx\n')
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(config, 'ROOT', tmp_path / 'site-packages')
    monkeypatch.delenv('TYPESAFE_API_KEY', raising=False)
    monkeypatch.delenv('WAKE_WORD', raising=False)
    loaded = config.load_config()
    assert loaded.typesafe_api_key == 'local-key'
    assert loaded.wake_word == str(tmp_path / 'models' / 'custom.onnx')


def test_environment_overrides_env_file(tmp_path, monkeypatch):
    (tmp_path / '.env').write_text('TYPESAFE_API_KEY=file-key\n')
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv('TYPESAFE_API_KEY', 'environment-key')
    assert config.load_config().typesafe_api_key == 'environment-key'


def test_source_config_falls_back_to_project_env(tmp_path, monkeypatch):
    project = tmp_path / 'project'
    project.mkdir()
    (project / '.env').write_text('TYPESAFE_API_KEY=project-key\nWAKE_WORD=models/custom.onnx\n')
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(config, 'ROOT', project)
    monkeypatch.delenv('TYPESAFE_API_KEY', raising=False)
    monkeypatch.delenv('WAKE_WORD', raising=False)
    loaded = config.load_config()
    assert loaded.typesafe_api_key == 'project-key'
    assert loaded.wake_word == str(project / 'models' / 'custom.onnx')


def test_environment_model_path_uses_working_directory_without_env_file(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(config, 'ROOT', tmp_path / 'site-packages')
    monkeypatch.setenv('WAKE_WORD', 'models/custom.onnx')
    assert config.load_config().wake_word == str(tmp_path / 'models' / 'custom.onnx')


def test_detailed_logs_defaults_off_and_opts_in_via_env(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(config, 'ROOT', tmp_path / 'site-packages')
    monkeypatch.delenv('NUDGE_DETAILED_LOGS', raising=False)
    assert config.load_config().detailed_logs is False

    monkeypatch.setenv('NUDGE_DETAILED_LOGS', '1')
    assert config.load_config().detailed_logs is True


def test_default_wake_word_resolves_to_bundled_hey_nudge(tmp_path, monkeypatch):
    package_dir = tmp_path / 'site-packages' / 'nudge'
    packaged_model = package_dir / 'models' / 'hey_nudge.onnx'
    packaged_model.parent.mkdir(parents=True)
    packaged_model.write_bytes(b'onnx')
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(config, 'PACKAGE', package_dir)
    monkeypatch.setattr(config, 'ROOT', tmp_path / 'site-packages')
    monkeypatch.delenv('WAKE_WORD', raising=False)
    assert config.load_config().wake_word == str(packaged_model)

    for value in ('HEY_NUDGE', 'models/hey_nudge.onnx', r'models\hey_nudge.onnx', './models/hey_nudge.onnx'):
        monkeypatch.setenv('WAKE_WORD', value)
        assert config.load_config().wake_word == str(packaged_model)


def test_source_checkout_and_local_override_wake_word(tmp_path, monkeypatch):
    project = tmp_path / 'project'
    source_model = project / 'models' / 'hey_nudge.onnx'
    source_model.parent.mkdir(parents=True)
    source_model.write_bytes(b'source')
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(config, 'PACKAGE', project / 'nudge')
    monkeypatch.setattr(config, 'ROOT', project)
    monkeypatch.delenv('WAKE_WORD', raising=False)
    assert config.load_config().wake_word == str(source_model)

    local_model = tmp_path / 'models' / 'hey_nudge.onnx'
    local_model.parent.mkdir(parents=True)
    local_model.write_bytes(b'override')
    monkeypatch.setenv('WAKE_WORD', 'models/hey_nudge.onnx')
    assert config.load_config().wake_word == str(local_model)

    absolute_model = tmp_path / 'custom.onnx'
    monkeypatch.setenv('WAKE_WORD', str(absolute_model))
    assert config.load_config().wake_word == str(absolute_model)


def test_named_and_empty_wake_words_stay_unchanged(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(config, 'ROOT', tmp_path / 'site-packages')
    monkeypatch.setenv('WAKE_WORD', 'hey_jarvis')
    assert config.load_config().wake_word == 'hey_jarvis'

    monkeypatch.setenv('WAKE_WORD', '')
    assert config.load_config().wake_word == ''
