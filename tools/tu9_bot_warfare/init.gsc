init()
{
    if (getdvar("bots_manage_fill") == "")
        setdvar("bots_manage_fill", 6);
    setdvar("bots_main_firstIsHost", 1);
}

main()
{
    codxe_log("Bot Warfare TU9: source graph loaded");
    while (!isdefined(level.gametypestarted) || !level.gametypestarted)
        wait 0.05;
    scripts\mp\bots_adapter_codxe::init();
    level thread scripts\mp\bots::init();
    level thread scripts\mp\bots_menu::init();
}
