from fdir_rule_engine.main import main


def test_whole_program_works_with_sample_file(tmp_path, capsys):
    plot_file = tmp_path / "plot.png"
    result = main(["data/normal_telemetry.csv", str(plot_file)])
    assert result == 0
    assert plot_file.exists()
    assert "Loaded 10 rows" in capsys.readouterr().out


def test_parameter_option_plots_chosen_parameter(tmp_path, capsys):
    plot_file = tmp_path / "voltage.png"
    result = main(
        [
            "--parameter",
            "battery_voltage_v",
            "data/normal_telemetry.csv",
            str(plot_file),
        ]
    )
    assert result == 0
    assert plot_file.exists()


def test_unknown_parameter_prints_error(capsys):
    result = main(["data/normal_telemetry.csv", "--parameter", "fuel"])
    assert result == 1
    assert "unknown parameter" in capsys.readouterr().out


def test_missing_file_prints_error(capsys):
    result = main(["nope.csv"])
    assert result == 1
    assert "Error" in capsys.readouterr().out


def test_bad_column_prints_error(tmp_path, capsys):
    bad_file = tmp_path / "bad.csv"
    bad_file.write_text("time,temp\n2026-12-08T10:00:00,20.0\n")
    result = main([str(bad_file)])
    assert result == 1
    assert "Missing required column" in capsys.readouterr().out


def test_no_arguments_prints_usage(capsys):
    result = main([])
    assert result == 1
    assert "Usage" in capsys.readouterr().out


def test_parameter_missing_from_file_prints_error(tmp_path, capsys):
    args = ["--parameter", "battery_current_a", "data/normal_telemetry.csv"]
    assert main(args + [str(tmp_path / "x.png")]) == 1
    assert "no column" in capsys.readouterr().out


def test_every_parameter_plots_end_to_end(tmp_path, capsys):
    csv = tmp_path / "all.csv"
    csv.write_text(
        "timestamp,battery_temperature_c,battery_voltage_v,battery_current_a,"
        "solar_panel_power_w,reaction_wheel_speed_rpm,comms_link_status\n"
        "2026-12-08T10:00:00,20.0,28.0,2.5,120.0,2500,1\n"
        "2026-12-08T10:01:00,20.4,27.9,2.6,118.0,2510,0\n"
    )
    for name in [
        "battery_temperature_c",
        "battery_voltage_v",
        "battery_current_a",
        "solar_panel_power_w",
        "reaction_wheel_speed_rpm",
        "comms_link_status",
    ]:
        plot_file = tmp_path / f"{name}.png"
        assert main(["--parameter", name, str(csv), str(plot_file)]) == 0
        assert plot_file.exists()
    assert "Plot saved" in capsys.readouterr().out
