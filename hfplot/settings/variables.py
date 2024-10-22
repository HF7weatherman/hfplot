import cmocean

class variable:
    def __init__(self, sname, lname="FIXME", fname="FIXME", psd_name="FIXME",
                 dims="3d", unit="FIXME", unit_zv="FIXME", cmap="FIXME",
                 extend='both', level=(-1.0, 1.1, 0.1)):

        # -- basic properties
        self.sname = sname
        self.lname = lname
        self.fname = fname
        self.psd_name = psd_name
        self.dims = dims
        self.unit = unit
        self.unit_zv = unit_zv
        self.cmap = cmap
        self.extend = extend

        # -- derived properties
        self.slabel = f'{sname} / {unit}'
        self.llabel = f'{lname} / {unit}'
        self.flabel = f'{fname} / {unit}'
        self.slabel_zv = f'{sname} / {unit_zv}'
        self.llabel_zv = f'{lname} / {unit_zv}'
        self.flabel_zv = f'{fname} / {unit_zv}'
        self.label_psd = f'{psd_name} / {unit_zv}'


out_var_3d = {
    'ua': variable(
        sname="ua", lname="Zonal wind", fname="$u$",
        psd_name="$\mathrm{P}_{\mathrm{uu}}$",
        unit="$\mathrm{m\,s^{-1}}$", unit_zv="$\mathrm{m^{2}\,s^{-2}}$",
        cmap="RdYlBu_r",
    ),
    'va': variable(
        sname="va", lname="meridional wind", fname="$v$",
        psd_name="$\mathrm{P}_{\mathrm{vv}}$",
        unit="$\mathrm{m\,s^{-1}}$", unit_zv="$\mathrm{m^{2}\,s^{-2}}$",
        cmap="RdYlBu_r",
    ),
    'wa': variable(
        sname="wa", lname="vertical wind", fname="$w$",
        psd_name="$\mathrm{P}_{\mathrm{ww}}$", unit="$\mathrm{mm\,s^{-1}}$",
        unit_zv="$\mathrm{mm^{2}\,s^{-2}}$", cmap="RdGy_r",
    ),
    'ta': variable(
        sname="ta", lname="temperature", fname="$T$",
        psd_name="$\mathrm{P}_{\mathrm{TT}}$", unit="K",
        unit_zv="$\mathrm{K^{2}}$", cmap="RdYlBu_r",
    ),
    'hus': variable(
        sname="hus", lname="specific humidity", unit="$\mathrm{g\,kg^{-1}}$",
        unit_zv="$\mathrm{g^{2}\,kg^{-2}}$", cmap="YlGnBu",
    ),
    'rho': variable(
        sname="rho", lname="density", unit="$\mathrm{kg\,m^{-3}}$",
        unit_zv="$\mathrm{kg^{2}\,m^{-6}}$", cmap="viridis_r",
    ),
    'clw': variable(
        sname="clw", lname="mass fraction of cloud liquid water in air",
        unit="$\mathrm{g\,kg^{-1}}$", unit_zv="$\mathrm{g^{2}\,kg^{-2}}$",
        cmap="YlGnBu",
    ),
    'cli': variable(
        sname="cli", lname="mass fraction of cloud ice in air",
        unit="$\mathrm{g\,kg^{-1}}$", unit_zv="$\mathrm{g^{2}\,kg^{-2}}$",
        cmap="YlGnBu",
    ),
    'clt': variable(
        sname="clt", lname="mass fraction of cloud total water in air",
        unit="$\mathrm{g\,kg^{-1}}$", unit_zv="$\mathrm{g^{2}\,kg^{-2}}$",
        cmap="YlGnBu",
    ),
    'ddt_ua_adv': variable(
        sname="ddt_ua_adv", lname="d$\overline{u}$/d$t$ by adv.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$",
        unit_zv="$\mathrm{m^{2}\,s^{-2}\,day^{-2}}$",
        cmap=cmocean.cm.balance,
    ),
    'ddt_ua_cor': variable(
        sname="ddt_ua_cor", lname="d$\overline{u}$/d$t$ by cor.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$",
        unit_zv="$\mathrm{m^{2}\,s^{-2}\,day^{-2}}$",
        cmap=cmocean.cm.balance,
    ),
    'ddt_ua_dmp': variable(
        sname="ddt_ua_dmp", lname="d$\overline{u}$/d$t$ by dmp.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$",
        unit_zv="$\mathrm{m^{2}\,s^{-2}\,day^{-2}}$",
        cmap=cmocean.cm.balance,
    ),
    'ddt_ua_dyn': variable(
        sname="ddt_ua_dyn", lname="d$\overline{u}$/d$t$ by dyn.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$",
        unit_zv="$\mathrm{m^{2}\,s^{-2}\,day^{-2}}$",
        cmap=cmocean.cm.balance,
    ),
    'ddt_ua_hdf': variable(
        sname="ddt_ua_hdf", lname="d$\overline{u}$/d$t$ by hdf.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$",
        unit_zv="$\mathrm{m^{2}\,s^{-2}\,day^{-2}}$",
        cmap=cmocean.cm.balance,
    ),
    'ddt_ua_pgr': variable(
        sname="ddt_ua_pgr", lname="d$\overline{u}$/d$t$ by pgr.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$",
        unit_zv="$\mathrm{m^{2}\,s^{-2}\,day^{-2}}$",
        cmap=cmocean.cm.balance,
    ),
    'tend_ua_vdf': variable(
        sname="tend_ua_vdf", lname="d$\overline{u}$/d$t$ by vdf.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$",
        unit_zv="$\mathrm{m^{2}\,s^{-2}\,day^{-2}}$",
        cmap=cmocean.cm.balance,
    ),
    'ddt_ua_pgrdmp': variable(
        sname="ddt_ua_pgrdmp", lname="d$\overline{u}$/d$t$ by pgr. & dmp.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$",
        unit_zv="$\mathrm{m^{2}\,s^{-2}\,day^{-2}}$",
        cmap=cmocean.cm.balance,
    ),
    'ddt_ua_pgrdmphdf': variable(
        sname="ddt_ua_pgrdmphdf", lname="d$\overline{u}$/d$t$ by pgr. & dmp. & hdf.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$",
        unit_zv="$\mathrm{m^{2}\,s^{-2}\,day^{-2}}$",
        cmap=cmocean.cm.balance,
    ),
    'ddt_ua_corvdf': variable(
        sname="ddt_ua_corvdf", lname="d$\overline{u}$/d$t$ by cor. & vdf.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$",
        unit_zv="$\mathrm{m^{2}\,s^{-2}\,day^{-2}}$",
        cmap=cmocean.cm.balance,
    ),
    'ddt_ua_advcor': variable(
        sname="ddt_ua_advcor", lname="d$\overline{u}$/d$t$ by adv. & cor.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$",
        unit_zv="$\mathrm{m^{2}\,s^{-2}\,day^{-2}}$",
        cmap=cmocean.cm.balance,
    ),
    'ddt_ua_hdfvdf': variable(
        sname="ddt_ua_hdfvdf", lname="d$\overline{u}$/d$t$ by hdf. & vdf.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$",
        unit_zv="$\mathrm{m^{2}\,s^{-2}\,day^{-2}}$",
        cmap=cmocean.cm.balance,
    ),
    'ddt_ua': variable(
        sname="ddt_ua", lname="d$\overline{u}$/d$t$",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
    ),
    'ddt_ua_res': variable(
        sname="ddt_ua_res", lname="d$\overline{u}$/d$t$ residual",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
    ),
    'ddt_ua_mod': variable(
        sname="ddt_ua_mod", lname="d$\overline{u}$/d$t$ by model",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
    ),
    'tend_ta_dyn': variable(
        sname="tend_ta_dyn", unit="\mathrm{K\,day^{-1}}$",
        unit_zv="\mathrm{K^{2}\,day^{-2}}$", cmap=cmocean.cm.balance,
    ),
    'tend_ta_vdf': variable(
        sname="tend_ta_vdf", unit="$\mathrm{K\,day^{-1}}$",
        unit_zv="\mathrm{K^{2}\,day^{-2}}$", cmap=cmocean.cm.balance,
    ),
    'tend_ta_mig': variable(
        sname="tend_ta_mig", unit="$\mathrm{K\,day^{-1}}$",
        unit_zv="\mathrm{K^{2}\,day^{-2}}$", cmap=cmocean.cm.balance,
    ),
    'tend_ta_rsw': variable(
        sname="tend_ta_rsw", unit="$\mathrm{K\,day^{-1}}$",
        unit_zv="\mathrm{K^{2}\,day^{-2}}$", cmap=cmocean.cm.balance,
    ),
    'tend_ta_rlw': variable(
        sname="tend_ta_rlw", unit="$\mathrm{K\,day^{-1}}$",
        unit_zv="\mathrm{K^{2}\,day^{-2}}$", cmap=cmocean.cm.balance,
    ),
    'tend_ta_rad': variable(
        sname="tend_ta_rad", unit="$\mathrm{K\,day^{-1}}$",
        unit_zv="\mathrm{K^{2}\,day^{-2}}$", cmap=cmocean.cm.balance,
    ),
    'tend_ta_net': variable(
        sname="tend_ta_net", unit="$\mathrm{K\,day^{-1}}$",
        unit_zv="\mathrm{K^{2}\,day^{-2}}$", cmap=cmocean.cm.balance,
    ),
    'tend_ta_dif': variable(
        sname="ta_dif", unit="$\mathrm{K\,day^{-1}}$",
        unit_zv="\mathrm{K^{2}\,day^{-2}}$", cmap=cmocean.cm.balance,
    ),
    'bvf2': variable(
        sname="bfv2", lname="squared Brunt-Väisälä frequency", fname="N$^{2}$",
        unit="s$^{-2}$", unit_zv="$\mathrm{s^{-4}}$", cmap="RdYlBu_r",
    ),
    'GWMF': variable(
        sname="GWMF", lname="Gravity wave momentum flux",
        fname="${ρ}_{\mathrm{0}}\,\langle\,\overline{u'w'}\rangle$",
        unit="mPa", unit_zv="$(\mathrm{N}^{2}\,\mathrm{m}^{-2}$)",
        cmap=cmocean.cm.delta,
    ),
    'qO3_phy': variable(
        sname="qO3_phy", lname="ozone mass concentration",
        fname="$conc(\mathrm{O_{3}})$", unit="mg$\,$kg$^{-1}$",
        unit_zv="mg$^{2}\,$kg$^{-2}$", cmap=cmocean.cm.dense, extend='max',
    ),
    'tend_qO3_phy': variable(
        sname="tend_qO3_phy",
        lname="tendency of ozone concentration\ndue to parameterized processes",
        fname="$\dot{conc}(\mathrm{O_{3}})$", unit="mg$\,$kg$^{-1}\,$day$^{-1}$",
        unit_zv="mg$^{2}\,$kg$^{-2}\,$day$^{-1}$", cmap=cmocean.cm.balance,
    ),
    'tend_qO3_car': variable(
        sname="tend_qO3_car",
        lname="tendency of ozone concentration\ndue to Cariolle scheme",
        fname="$\dot{conc}(\mathrm{O_{3}})$", unit="mg$\,$kg$^{-1}\,$day$^{-1}$",
        unit_zv="mg$^{2}\,$kg$^{-2}\,$day$^{-1}$", cmap=cmocean.cm.balance,
    ),
    'xo3': variable(
        sname="xo3", lname="ozone volume mixing ratio",
        fname="$conc(\mathrm{O_{3}})$", unit="mol$\,$mol$^{-1}$",
        unit_zv="mol$^{2}\,$mol$^{-2}$", cmap=cmocean.cm.dense, extend='max',
    )
}

out_var_2d = {
    'pr': variable(
        sname="pr", lname="precipitation rate", dims="flx2d",
        unit="$\mathrm{mm\,d^{-1}}$", unit_zv="$\mathrm{mm^{2}\,day^{-2}}$",
        cmap="YlGnBu",
    ),
    'prw': variable(
        sname="prw", lname="total column integrated water vapor", dims="atm2d",
        unit="$\mathrm{kg\,m^{-2}}$", unit_zv="$\mathrm{kg^{4}\,m^{-4}}$",
        cmap="inferno_r",
    ),
    'tas': variable(
        sname="tas", lname="2m air temperature", dims="atm2d",
        unit="$^{\circ}\,$C", unit_zv="$^{\circ}\,\mathrm{C}^{2}$",
        cmap="RdYlBu_r",
    ),
    'dew2': variable(
        sname="dew2", lname="2m dewpoint", dims="atm2d", unit="$^{\circ}\,$C",
        unit_zv="$^{\circ}\,\mathrm{C}^{2}$", cmap="RdYlBu_r",
    ),
    'rh2': variable(
        sname="rh2", lname="2m relative humidity", dims="atm2d", unit="%",
        unit_zv="%$^{2}$", cmap="BuPu",
    ),
    'uas': variable(
        sname="uas", lname="10m u-wind component", dims="atm2d",
        unit="m$\,$s$^{-1}$", unit_zv="m$^{2}\,$s$^{-2}$", cmap="RdYlBu_r",
    ),
    'vas': variable(
        sname="vas", lname="10m v-wind component", dims="atm2d",
        unit="m$\,$s$^{-1}$", unit_zv="m$^{2}\,$s$^{-2}$", cmap="RdYlBu_r",
    ),
    'sfcwind': variable(
        sname="sfcwind", lname="10m windspeed", dims="atm2d", unit="m$\,$s$^{-1}$",
        unit_zv="m$^{2}\,$s$^{-2}$", cmap="BuPu",
    ),
    'psl': variable(
        sname="psl", lname="pressure at sea level", dims="atm2d", unit="hPa",
        unit_zv="hPa$^{2}$", cmap="RdGy_r",
    ),
    'clivi': variable(
        sname="clivi", lname="total column integrated cloud ice", dims="atm2d",
        unit="g$\,$m$^{-2}$", unit_zv="g$^{2}\,$m$^{-4}$", cmap="BuPu",
    ),
    'cllvi': variable(
        sname="cllvi", lname="total column integrated cloud liquid water",
        dims="atm2d", unit="g$\,$m$^{-2}$", unit_zv="g$^{2}\,$m$^{-4}$",
        cmap="BuPu",
    ),
    'clwvi': variable(
        sname="clwvi", lname="total column integrated cloud water", dims="atm2d",
        unit="g$\,$m$^{-2}$", unit_zv="g$^{2}\,$m$^{-4}$", cmap="BuPu",
    ),
    'clt': variable(
        sname="clt", lname="total cloud cover", dims="atm2d", unit="%",
        unit_zv="%$^{2}$", cmap="Greys",
    ),
    'sic': variable(
        sname="sic", lname="sea ice concentration", dims="atm2d", unit="%",
        unit_zv="%$^{2}$", cmap="Blues_r",
    ),
    'sst': variable(
        sname="sst", lname="sea surface temperature", unit="$^{\circ}\,$C",
        unit_zv="$^{\circ}\,\mathrm{C}^{2}$", cmap="RdYlBu_r",
    ),
    'ts': variable(
        sname="ts", lname="surface temperature", dims="atm2d", unit="K",
        unit_zv="K$^{2}$", cmap="RdYlBu_r",
    ),
    'rldscs': variable(
        sname="rldscs", lname="surface downwelling clear sky longwave radiation",
        dims="flx2d", unit="W$\,$m$^{-2}$", cmap="RdYlBu_r",
    )
}


tem_var = {
    'ws': variable(
        sname="ws", lname="w*", fname="$w^{*}$", unit="$\mathrm{mm\,s^{-1}}$",
        cmap=cmocean.cm.balance,
    ),
    'vs': variable(
        sname="vs", lname="v*", fname="$v^{*}$", unit="$\mathrm{mm\,s^{-1}}$",
        cmap=cmocean.cm.balance,
    ),
    'ub': variable(
        sname="ub", lname="$\overline{u}$", fname="$\overline{u}$",
        unit="$\mathrm{m\,s^{-1}}$", cmap=cmocean.cm.balance,
    ),
    'fuy': variable(
        sname="fuy", lname="EP flux phi-comp.", unit="$\mathrm{10^{4}\,kg\,s^{-2}}$",
        cmap=cmocean.cm.balance,
    ),
    'fuz': variable(
        sname="fuz", lname="EP flux z-comp.", unit="$\mathrm{10^{4}\,kg\,s^{-2}}$",
        cmap=cmocean.cm.balance,
    ),
    'duvsad': variable(
        sname="duvsad", lname="d$\overline{u}$/d$t$ by v*-adv.",
        fname="$\partial\overline{u}/\partial$$t$ by $v^{*}$-adv.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
    ),
    'duwsad': variable(
        sname="duwsad", lname="d$\overline{u}$/d$t$ by w*-adv.",
        fname="$\partial\overline{u}/\partial$$t$ by $w^{*}$-adv.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
    ),
    'duepy': variable(
        sname="duepy", lname="d$\overline{u}$/d$t$ by EP-flux φ-div.",
        fname="$\partial\overline{u}/\partial$$t$ by EP-flux φ-div.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
    ),
    'duepz': variable(
        sname="duepz", lname="d$\overline{u}$/d$t$ by EP-flux z-div.",
        fname="$\partial\overline{u}/\partial$$t$ by EP-flux z-div.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
    ),
    'duepy_gw': variable(
        sname="duepy_gw", lname="d$\overline{u}$/d$t$ by GW EP-flux φ-div.",
        fname="$\partial\overline{u}/\partial$$t$ by GW EP-flux φ-div.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
    ),
    'duepz_gw': variable(
        sname="duepz_gw", lname="d$\overline{u}$/d$t$ by GW EP-flux z-div.",
        fname="$\partial\overline{u}/\partial$$t$ by GW EP-flux z-div.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
    ),
    'duepy_pw': variable(
        sname="duepy_pw", lname="d$\overline{u}$/d$t$ by PW EP-flux φ-div.",
        fname="$\partial\overline{u}/\partial$$t$ by PW EP-flux φ-div.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
    ),
    'duepz_pw': variable(
        sname="duepz_pw", lname="d$\overline{u}$/d$t$ by PW EP-flux z-div.",
        fname="$\partial\overline{u}/\partial$$t$ by PW EP-flux z-div.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
    ),
    'duep_gw': variable(
        sname="duep_gw", lname="d$\overline{u}$/d$t$ by GW EP-flux div.",
        fname="$\partial\overline{u}/\partial$$t$ by GW EP-flux div.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
    ),
    'duep_pw': variable(
        sname="duep_pw", lname="d$\overline{u}$/d$t$ by PW EP-flux div.",
        fname="$\partial\overline{u}/\partial$$t$ by PW EP-flux div.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
    ),
    'duepz_gw_nores': variable(
        sname="duepz_gw_nores",
        lname="d$\overline{u}$/d$t$ by GW EP-flux z-div. + residual",
        fname="$\partial\overline{u}/\partial$$t$ by GW EP-flux z-div. + residual",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
    ),
    'duepz_nores': variable(
        sname="duepz_nores",
        lname="d$\overline{u}$/d$t$ by EP-flux z-div. + residual",
        fname="$\partial\overline{u}/\partial$$t$ by EP-flux z-div. + residual",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
    ),
    'duep_nores': variable(
        sname="duepz_nores", lname="d$\overline{u}$/d$t$ by EP-flux div. + residual",
        fname="$\partial\overline{u}/\partial$$t$ by EP-flux div. + residual",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
    ),
    'duad': variable(
        sname="duad", lname="d$\overline{u}$/d$t$ by residual adv.",
        fname="$\partial\overline{u}/\partial$$t$ by residual advection",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap="RdBu_r",
        ),
    'duep': variable(
        sname="duep", lname="d$\overline{u}$/d$t$ by EP-flux div.",
        fname="$\partial\overline{u}/\partial$$t$ by EP-flux div.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
    ),
    'dures': variable(
        sname="dures", lname="d$\overline{u}$/d$t$ residual",
        fname="$\partial\overline{u}/\partial$$t$ residual",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
    ),
    'ddt_ub': variable(
        sname="ddt_ub", lname="d$\overline{u}$/d$t$",
        fname="$\partial\overline{u}/\partial$$t$",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
    ),
    'dutem': variable(
        sname="dutem", lname="d$\overline{u}$/d$t$ by TEM diag.",
        fname="$\partial\overline{u}/\partial$$t by TEM diag.$",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
    ),
    'psi': variable(
        sname="psi", lname="Residual stream function",
        unit="$\mathrm{10^{6}\,kg\,s^{-1}}$", cmap="RdBu_r",
    ),
    'fu': variable(
        sname="fu", lname="EP flux", unit="$\mathrm{10^{4}\,kg\,s^{-2}}$",
        cmap=cmocean.cm.balance,
    ),
    'grad_ZONAL_MEAN_GWMF': variable(
        sname="dugw", lname=("d$\overline{u}$/d$t$ by GWMF z-div."),
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
    ),
    'grad_ZONAL_MEAN_GWMF_EN': variable(
        sname="dugw_e", lname=("d$\overline{u}$/d$t$ by eastward GWMF z-div."),
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
    ),
    'grad_ZONAL_MEAN_GWMF_WS': variable(
        sname="dugw_w", lname=("d$\overline{u}$/d$t$ by westward GWMF z-div."),
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
    ),
    'ddt_ua': variable(
        sname="ddt_ua", lname="d$\overline{u}$/d$t$",
        fname="$\partial\overline{u}/\partial$$t$",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
    ),
    'dures_ub': variable(
        sname="dures_ub", lname="d$\overline{u}$/d$t$ residual",
        fname="$\partial\overline{u}/\partial$$t$ residual",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
    ),
    'dures_ua': variable(
        sname="dures_ua", lname="d$\overline{u}$/d$t$ residual",
        fname="$\partial\overline{u}/\partial$$t$ residual",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
    )
}