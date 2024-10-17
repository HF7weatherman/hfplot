 # ==============================================================================
#                        I M P O R T   P A C K A G E S
# ==============================================================================
import numpy as np
import cmocean


# ==============================================================================
#                              C L A S S E S
# ==============================================================================
class variable:
    def __init__(self, sname, lname="FIXME", fname="FIXME", psd_name="FIXME",
                 dims="3d", unit="FIXME", unit_zv="FIXME", cmap="FIXME",
                 extend='both', level=(-1.0, 1.1, 0.1), del_level=None,
                 del_fct=0.1, del_cmap=cmocean.cm.balance):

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
        self.level = np.arange(level[0], level[1], level[2])
        self.limit = [level[0], level[1] - level[2]]

        # -- delta properties
        del_range = ((level[1] - level[0]) - level[2]) * del_fct
        del_step = level[2] * del_fct * 2
        del_start = -1 * del_range + 0.5 * del_step
        del_stop = del_range + 0.5 * del_step

        if not del_level:
            self.del_level = np.arange(del_start, del_stop, del_step)
        else:
            self.del_level = np.arange(del_level[0], del_level[1], del_level[2])
        self.del_cmap = del_cmap


class experiment:
    def __init__(self, name, exp_dir, label, group=None, spd=None, color=None,
                 ls=None, lw=1.0, zorder=0):
        self.name = name
        self.exp_dir = exp_dir
        self.label = label
        self.group = group
        self.spd = spd
        self.color = color
        self.ls = ls
        self.lw = lw
        self.zorder = zorder


# =============================================================================
#                            A T T R I B U T E S
# =============================================================================
out_var_3d = {
    'ua': variable(
        sname="ua", lname="Zonal wind", fname="$u$",
        psd_name="$\mathrm{P}_{\mathrm{uu}}$",
        unit="$\mathrm{m\,s^{-1}}$", unit_zv="$\mathrm{m^{2}\,s^{-2}}$",
        cmap="RdYlBu_r", level=(-50.0, 60.0, 10.0)
    ),
    'va': variable(
        sname="va", lname="meridional wind", fname="$v$",
        psd_name="$\mathrm{P}_{\mathrm{vv}}$",
        unit="$\mathrm{m\,s^{-1}}$", unit_zv="$\mathrm{m^{2}\,s^{-2}}$",
        cmap="RdYlBu_r", level=(-2.0, 2.4, 0.4)
    ),
    'wa': variable(
        sname="wa", lname="vertical wind", fname="$w$",
        psd_name="$\mathrm{P}_{\mathrm{ww}}$", unit="$\mathrm{mm\,s^{-1}}$",
        unit_zv="$\mathrm{mm^{2}\,s^{-2}}$", cmap="RdGy_r", level=(-5, 6, 1)
    ),
    'ta': variable(
        sname="ta", lname="temperature", fname="$T$",
        psd_name="$\mathrm{P}_{\mathrm{TT}}$", unit="K",
        unit_zv="$\mathrm{K^{2}}$", cmap="RdYlBu_r", level=(200.0, 310.0, 10.0),
        del_fct=0.05
    ),
    'hus': variable(
        sname="hus", lname="specific humidity", unit="$\mathrm{g\,kg^{-1}}$",
        unit_zv="$\mathrm{g^{2}\,kg^{-2}}$", cmap="YlGnBu",
        level=(0.0, 16.5, 1.5), del_fct=0.05
    ),
    'rho': variable(
        sname="rho", lname="density", unit="$\mathrm{kg\,m^{-3}}$",
        unit_zv="$\mathrm{kg^{2}\,m^{-6}}$", cmap="viridis_r",
        level=(0.2, 1.3, 0.1), del_fct=0.05
    ),
    'clw': variable(
        sname="clw", lname="mass fraction of cloud liquid water in air",
        unit="$\mathrm{g\,kg^{-1}}$", unit_zv="$\mathrm{g^{2}\,kg^{-2}}$",
        cmap="YlGnBu", level=(0.0, 0.011, 0.001), del_fct=0.05
    ),
    'cli': variable(
        sname="cli", lname="mass fraction of cloud ice in air",
        unit="$\mathrm{g\,kg^{-1}}$", unit_zv="$\mathrm{g^{2}\,kg^{-2}}$",
        cmap="YlGnBu", level=(0.0, 0.011, 0.001), del_fct=0.05
    ),
    'clt': variable(
        sname="clt", lname="mass fraction of cloud total water in air",
        unit="$\mathrm{g\,kg^{-1}}$", unit_zv="$\mathrm{g^{2}\,kg^{-2}}$",
        cmap="YlGnBu", level=(0.0, 0.011, 0.001), del_fct=0.05
    ),
    'ddt_ua_adv': variable(
        sname="ddt_ua_adv", lname="d$\overline{u}$/d$t$ by adv.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$",
        unit_zv="$\mathrm{m^{2}\,s^{-2}\,day^{-2}}$",
        cmap=cmocean.cm.balance, level=(-1.8, 2.2, 0.4)
    ),
    'ddt_ua_cor': variable(
        sname="ddt_ua_cor", lname="d$\overline{u}$/d$t$ by cor.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$",
        unit_zv="$\mathrm{m^{2}\,s^{-2}\,day^{-2}}$",
        cmap=cmocean.cm.balance, level=(-1.8, 2.2, 0.4)
    ),
    'ddt_ua_dmp': variable(
        sname="ddt_ua_dmp", lname="d$\overline{u}$/d$t$ by dmp.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$",
        unit_zv="$\mathrm{m^{2}\,s^{-2}\,day^{-2}}$",
        cmap=cmocean.cm.balance, level=(-1.8, 2.2, 0.4)
    ),
    'ddt_ua_dyn': variable(
        sname="ddt_ua_dyn", lname="d$\overline{u}$/d$t$ by dyn.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$",
        unit_zv="$\mathrm{m^{2}\,s^{-2}\,day^{-2}}$",
        cmap=cmocean.cm.balance, level=(-1.8, 2.2, 0.4)
    ),
    'ddt_ua_hdf': variable(
        sname="ddt_ua_hdf", lname="d$\overline{u}$/d$t$ by hdf.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$",
        unit_zv="$\mathrm{m^{2}\,s^{-2}\,day^{-2}}$",
        cmap=cmocean.cm.balance, level=(-1.8, 2.2, 0.4)
    ),
    'ddt_ua_pgr': variable(
        sname="ddt_ua_pgr", lname="d$\overline{u}$/d$t$ by pgr.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$",
        unit_zv="$\mathrm{m^{2}\,s^{-2}\,day^{-2}}$",
        cmap=cmocean.cm.balance, level=(-1.8, 2.2, 0.4)
    ),
    'tend_ua_vdf': variable(
        sname="tend_ua_vdf", lname="d$\overline{u}$/d$t$ by vdf.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$",
        unit_zv="$\mathrm{m^{2}\,s^{-2}\,day^{-2}}$",
        cmap=cmocean.cm.balance, level=(-1.8, 2.2, 0.4)
    ),
    'ddt_ua_pgrdmp': variable(
        sname="ddt_ua_pgrdmp", lname="d$\overline{u}$/d$t$ by pgr. & dmp.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$",
        unit_zv="$\mathrm{m^{2}\,s^{-2}\,day^{-2}}$",
        cmap=cmocean.cm.balance, level=(-1.8, 2.2, 0.4)
    ),
    'ddt_ua_pgrdmphdf': variable(
        sname="ddt_ua_pgrdmphdf", lname="d$\overline{u}$/d$t$ by pgr. & dmp. & hdf.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$",
        unit_zv="$\mathrm{m^{2}\,s^{-2}\,day^{-2}}$",
        cmap=cmocean.cm.balance, level=(-1.8, 2.2, 0.4)
    ),
    'ddt_ua_corvdf': variable(
        sname="ddt_ua_corvdf", lname="d$\overline{u}$/d$t$ by cor. & vdf.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$",
        unit_zv="$\mathrm{m^{2}\,s^{-2}\,day^{-2}}$",
        cmap=cmocean.cm.balance, level=(-1.8, 2.2, 0.4)),
    'ddt_ua_advcor': variable(
        sname="ddt_ua_advcor", lname="d$\overline{u}$/d$t$ by adv. & cor.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$",
        unit_zv="$\mathrm{m^{2}\,s^{-2}\,day^{-2}}$",
        cmap=cmocean.cm.balance, level=(-1.8, 2.2, 0.4)
    ),
    'ddt_ua_hdfvdf': variable(
        sname="ddt_ua_hdfvdf", lname="d$\overline{u}$/d$t$ by hdf. & vdf.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$",
        unit_zv="$\mathrm{m^{2}\,s^{-2}\,day^{-2}}$",
        cmap=cmocean.cm.balance, level=(-1.8, 2.2, 0.4)
    ),
    'ddt_ua': variable(
        sname="ddt_ua", lname="d$\overline{u}$/d$t$",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
        level=(-1.8, 2.2, 0.4)
    ),
    'ddt_ua_res': variable(
        sname="ddt_ua_res", lname="d$\overline{u}$/d$t$ residual",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
        level=(-2.0, 2.4, 0.4)
    ),
    'ddt_ua_mod': variable(
        sname="ddt_ua_mod", lname="d$\overline{u}$/d$t$ by model",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
        level=(-2.0, 2.4, 0.4)
    ),
    'tend_ta_dyn': variable(
        sname="tend_ta_dyn", unit="\mathrm{K\,day^{-1}}$",
        unit_zv="\mathrm{K^{2}\,day^{-2}}$", cmap=cmocean.cm.balance,
        level=(-5.0, 6.0, 1.0)
    ),
    'tend_ta_vdf': variable(
        sname="tend_ta_vdf", unit="$\mathrm{K\,day^{-1}}$",
        unit_zv="\mathrm{K^{2}\,day^{-2}}$", cmap=cmocean.cm.balance,
        level=(-5.0, 6.0, 1.0)
    ),
    'tend_ta_mig': variable(
        sname="tend_ta_mig", unit="$\mathrm{K\,day^{-1}}$",
        unit_zv="\mathrm{K^{2}\,day^{-2}}$", cmap=cmocean.cm.balance,
        level=(-5.0, 6.0, 1.0)
    ),
    'tend_ta_rsw': variable(
        sname="tend_ta_rsw", unit="$\mathrm{K\,day^{-1}}$",
        unit_zv="\mathrm{K^{2}\,day^{-2}}$", cmap=cmocean.cm.balance,
        level=(-5.0, 6.0, 1.0)
    ),
    'tend_ta_rlw': variable(
        sname="tend_ta_rlw", unit="$\mathrm{K\,day^{-1}}$",
        unit_zv="\mathrm{K^{2}\,day^{-2}}$", cmap=cmocean.cm.balance,
        level=(-5.0, 6.0, 1.0)
    ),
    'tend_ta_rad': variable(
        sname="tend_ta_rad", unit="$\mathrm{K\,day^{-1}}$",
        unit_zv="\mathrm{K^{2}\,day^{-2}}$", cmap=cmocean.cm.balance,
        level=(-5.0, 6.0, 1.0)
    ),
    'tend_ta_net': variable(
        sname="tend_ta_net", unit="$\mathrm{K\,day^{-1}}$",
        unit_zv="\mathrm{K^{2}\,day^{-2}}$", cmap=cmocean.cm.balance,
        level=(-5.0, 6.0, 1.0)
    ),
    'tend_ta_dif': variable(
        sname="ta_dif", unit="$\mathrm{K\,day^{-1}}$",
        unit_zv="\mathrm{K^{2}\,day^{-2}}$", cmap=cmocean.cm.balance,
        level=(-5.0, 6.0, 1.0)
    ),
    'bvf2': variable(
        sname="bfv2", lname="squared Brunt-Väisälä frequency", fname="N$^{2}$",
        unit="s$^{-2}$", unit_zv="$\mathrm{s^{-4}}$", cmap="RdYlBu_r",
        level=(0.0, 0.0009, 0.0001), del_fct=0.05
    ),
    'GWMF': variable(
        sname="GWMF", lname="Gravity wave momentum flux",
        fname="${ρ}_{\mathrm{0}}\,\langle\,\overline{u'w'}\rangle$",
        unit="mPa", unit_zv="$(\mathrm{N}^{2}\,\mathrm{m}^{-2}$)",
        cmap=cmocean.cm.delta, level=(-5.0, 6.0, 1.0), del_fct=0.05
    ),
    'qO3_phy': variable(
        sname="qO3_phy", lname="ozone mass concentration",
        fname="$conc(\mathrm{O_{3}})$", unit="mg$\,$kg$^{-1}$",
        unit_zv="mg$^{2}\,$kg$^{-2}$", cmap=cmocean.cm.dense,
        level=(0.0, 16.5, 1.5), extend='max'
    ),
    'tend_qO3_phy': variable(
        sname="tend_qO3_phy",
        lname="tendency of ozone concentration\ndue to parameterized processes",
        fname="$\dot{conc}(\mathrm{O_{3}})$", unit="mg$\,$kg$^{-1}\,$day$^{-1}$",
        unit_zv="mg$^{2}\,$kg$^{-2}\,$day$^{-1}$", cmap=cmocean.cm.balance,
        level=(-.5, .6, .1)
    ),
    'tend_qO3_car': variable(
        sname="tend_qO3_car",
        lname="tendency of ozone concentration\ndue to Cariolle scheme",
        fname="$\dot{conc}(\mathrm{O_{3}})$", unit="mg$\,$kg$^{-1}\,$day$^{-1}$",
        unit_zv="mg$^{2}\,$kg$^{-2}\,$day$^{-1}$", cmap=cmocean.cm.balance,
        level=(-.5, .6, .1)
    ),
    'xo3': variable(
        sname="xo3", lname="ozone volume mixing ratio",
        fname="$conc(\mathrm{O_{3}})$", unit="mol$\,$mol$^{-1}$",
        unit_zv="mol$^{2}\,$mol$^{-2}$", cmap=cmocean.cm.dense,
        level=(0.0, 0.00001, 0.000001), extend='max'
    )
}


out_var_2d = {
    'pr': variable(
        sname="pr", lname="precipitation rate", dims="flx2d",
        unit="$\mathrm{mm\,d^{-1}}$", unit_zv="$\mathrm{mm^{2}\,day^{-2}}$",
        cmap="YlGnBu", level=(2.0, 24.0, 2.0), del_fct=0.5, del_cmap="BrBG"
    ),
    'prw': variable(
        sname="prw", lname="total column integrated water vapor", dims="atm2d",
        unit="$\mathrm{kg\,m^{-2}}$", unit_zv="$\mathrm{kg^{4}\,m^{-4}}$",
        cmap="inferno_r", level=(6.0, 72.0, 6.0), del_cmap="BrBG", del_fct=0.2),
    'tas': variable(
        sname="tas", lname="2m air temperature", dims="atm2d",
        unit="$^{\circ}\,$C", unit_zv="$^{\circ}\,\mathrm{C}^{2}$",
        cmap="RdYlBu_r", level=(-30.0, 35.0, 5.0), del_cmap="RdBu_r"
    ),
    'dew2': variable(
        sname="dew2", lname="2m dewpoint", dims="atm2d", unit="$^{\circ}\,$C",
        unit_zv="$^{\circ}\,\mathrm{C}^{2}$", cmap="RdYlBu_r",
        level=(-30.0, 35.0, 5.0), del_cmap="BrBG"
    ),
    'rh2': variable(
        sname="rh2", lname="2m relative humidity", dims="atm2d", unit="%",
        unit_zv="%$^{2}$", cmap="BuPu", level=(10.0, 100.0, 10.0),
        del_cmap="BrBG"
    ),
    'uas': variable(
        sname="uas", lname="10m u-wind component", dims="atm2d",
        unit="m$\,$s$^{-1}$", unit_zv="m$^{2}\,$s$^{-2}$", cmap="RdYlBu_r",
        level=(-15.0, 18.0, 3.0), del_cmap="RdBu_r"
    ),
    'vas': variable(
        sname="vas", lname="10m v-wind component", dims="atm2d",
        unit="m$\,$s$^{-1}$", unit_zv="m$^{2}\,$s$^{-2}$", cmap="RdYlBu_r",
        level=(-5.0, 6.0, 1.0), del_cmap="RdBu_r"
    ),
    'sfcwind': variable(
        sname="sfcwind", lname="10m windspeed", dims="atm2d", unit="m$\,$s$^{-1}$",
        unit_zv="m$^{2}\,$s$^{-2}$", cmap="BuPu", level=(1.5, 16.5, 1.5),
        del_cmap="RdBu_r"
    ),
    'psl': variable(
        sname="psl", lname="pressure at sea level", dims="atm2d", unit="hPa",
        unit_zv="hPa$^{2}$", cmap="RdGy_r", level=(980.0, 1035.0, 5.0),
        del_cmap="RdBu_r"
    ),
    'clivi': variable(
        sname="clivi", lname="total column integrated cloud ice", dims="atm2d",
        unit="g$\,$m$^{-2}$", unit_zv="g$^{2}\,$m$^{-4}$", cmap="BuPu",
        level=(10.0, 110.0, 10.0), del_cmap="BrBG"
    ),
    'cllvi': variable(
        sname="cllvi", lname="total column integrated cloud liquid water",
        dims="atm2d", unit="g$\,$m$^{-2}$", unit_zv="g$^{2}\,$m$^{-4}$",
        cmap="BuPu", level=(30.0, 330.0, 30.0), del_cmap="BrBG"
    ),
    'clwvi': variable(
        sname="clwvi", lname="total column integrated cloud water", dims="atm2d",
        unit="g$\,$m$^{-2}$", unit_zv="g$^{2}\,$m$^{-4}$", cmap="BuPu",
        level=(30.0, 330.0, 30.0), del_cmap="BrBG"
    ),
    'clt': variable(
        sname="clt", lname="total cloud cover", dims="atm2d", unit="%",
        unit_zv="%$^{2}$", cmap="Greys", level=(10.0, 100.0, 10.0),
        del_cmap="BrBG"
    ),
    'sic': variable(
        sname="sic", lname="sea ice concentration", dims="atm2d", unit="%",
        unit_zv="%$^{2}$", cmap="Blues_r", level=(10.0, 100.0, 10.0)
    ),
    'sst': variable(
        sname="sst", lname="sea surface temperature", unit="$^{\circ}\,$C",
        unit_zv="$^{\circ}\,\mathrm{C}^{2}$", cmap="RdYlBu_r",
        level=(0.0, 33.0, 3.0), del_level=(-2.2, 2.4, 0.4)
    ),
    'ts': variable(
        sname="ts", lname="surface temperature", dims="atm2d", unit="K",
        unit_zv="K$^{2}$", cmap="RdYlBu_r", level=(-30.0, 35.0, 5.0),
        del_cmap="RdBu_r"
    ),
    'rldscs': variable(
        sname="rldscs", lname="surface downwelling clear sky longwave radiation",
        dims="flx2d", unit="W$\,$m$^{-2}$", cmap="RdYlBu_r",
        level=(-1200.0, 1200.0, 200.0), del_cmap="RdBu_r")
}


tem_var = {
    'ws': variable(
        sname="ws", lname="w*", fname="$w^{*}$", unit="$\mathrm{mm\,s^{-1}}$",
        cmap=cmocean.cm.balance, level=(-1.5, 1.8, 0.3),
        del_level=(-0.9, 1.1, 0.2)
    ),
    'vs': variable(
        sname="vs", lname="v*", fname="$v^{*}$", unit="$\mathrm{mm\,s^{-1}}$",
        cmap=cmocean.cm.balance, level=(-350.0, 420.0, 70.0),
        del_level=(-180.0, 220.0, 40.0)
    ),
    'ub': variable(
        sname="ub", lname="$\overline{u}$", fname="$\overline{u}$",
        unit="$\mathrm{m\,s^{-1}}$", cmap=cmocean.cm.balance,
        level=(-50.0, 60.0, 10.0), del_level=(-22, 26, 4)
    ),
    'fuy': variable(
        sname="fuy", lname="EP flux phi-comp.", unit="$\mathrm{10^{4}\,kg\,s^{-2}}$",
        cmap=cmocean.cm.balance, level=(-400.0, 480.0, 80.0)
    ),
    'fuz': variable(
        sname="fuz", lname="EP flux z-comp.", unit="$\mathrm{10^{4}\,kg\,s^{-2}}$",
        cmap=cmocean.cm.balance, level=(-1.0, 1.2, 0.2)
    ),
    'duvsad': variable(
        sname="duvsad", lname="d$\overline{u}$/d$t$ by v*-adv.",
        fname="$\partial\overline{u}/\partial$$t$ by $v^{*}$-adv.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
        level=(-2.0, 2.5, 0.5), del_level=(-2.25, 2.75, 0.5)
    ),
    'duwsad': variable(
        sname="duwsad", lname="d$\overline{u}$/d$t$ by w*-adv.",
        fname="$\partial\overline{u}/\partial$$t$ by $w^{*}$-adv.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
        level=(-2.0, 2.5, 0.5), del_level=(-2.25, 2.75, 0.5)
    ),
    'duepy': variable(
        sname="duepy", lname="d$\overline{u}$/d$t$ by EP-flux φ-div.",
        fname="$\partial\overline{u}/\partial$$t$ by EP-flux φ-div.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
        level=(-2.0, 2.5, 0.5), del_level=(-2.25, 2.75, 0.5)
    ),
    'duepz': variable(
        sname="duepz", lname="d$\overline{u}$/d$t$ by EP-flux z-div.",
        fname="$\partial\overline{u}/\partial$$t$ by EP-flux z-div.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
        level=(-2.0, 2.5, 0.5), del_level=(-2.25, 2.75, 0.5)
    ),
    'duepy_gw': variable(
        sname="duepy_gw", lname="d$\overline{u}$/d$t$ by GW EP-flux φ-div.",
        fname="$\partial\overline{u}/\partial$$t$ by GW EP-flux φ-div.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
        level=(-2.0, 2.5, 0.5), del_level=(-2.25, 2.75, 0.5)
    ),
    'duepz_gw': variable(
        sname="duepz_gw", lname="d$\overline{u}$/d$t$ by GW EP-flux z-div.",
        fname="$\partial\overline{u}/\partial$$t$ by GW EP-flux z-div.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
        level=(-2.0, 2.5, 0.5), del_level=(-2.25, 2.75, 0.5)
    ),
    'duepy_pw': variable(
        sname="duepy_pw", lname="d$\overline{u}$/d$t$ by PW EP-flux φ-div.",
        fname="$\partial\overline{u}/\partial$$t$ by PW EP-flux φ-div.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
        level=(-2.0, 2.5, 0.5), del_level=(-2.25, 2.75, 0.5)
    ),
    'duepz_pw': variable(
        sname="duepz_pw", lname="d$\overline{u}$/d$t$ by PW EP-flux z-div.",
        fname="$\partial\overline{u}/\partial$$t$ by PW EP-flux z-div.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
        level=(-2.0, 2.5, 0.5), del_level=(-2.25, 2.75, 0.5)
    ),
    'duep_gw': variable(
        sname="duep_gw", lname="d$\overline{u}$/d$t$ by GW EP-flux div.",
        fname="$\partial\overline{u}/\partial$$t$ by GW EP-flux div.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
        level=(-2.0, 2.5, 0.5), del_level=(-2.25, 2.75, 0.5)
    ),
    'duep_pw': variable(
        sname="duep_pw", lname="d$\overline{u}$/d$t$ by PW EP-flux div.",
        fname="$\partial\overline{u}/\partial$$t$ by PW EP-flux div.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
        level=(-2.0, 2.5, 0.5), del_level=(-2.25, 2.75, 0.5)
    ),
    'duepz_gw_nores': variable(
        sname="duepz_gw_nores",
        lname="d$\overline{u}$/d$t$ by GW EP-flux z-div. + residual",
        fname="$\partial\overline{u}/\partial$$t$ by GW EP-flux z-div. + residual",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
        level=(-2.0, 2.5, 0.5), del_level=(-2.25, 2.75, 0.5)
    ),
    'duepz_nores': variable(
        sname="duepz_nores",
        lname="d$\overline{u}$/d$t$ by EP-flux z-div. + residual",
        fname="$\partial\overline{u}/\partial$$t$ by EP-flux z-div. + residual",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
        level=(-2.0, 2.5, 0.5), del_level=(-2.25, 2.75, 0.5)
    ),
    'duep_nores': variable(
        sname="duepz_nores", lname="d$\overline{u}$/d$t$ by EP-flux div. + residual",
        fname="$\partial\overline{u}/\partial$$t$ by EP-flux div. + residual",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
        level=(-2.0, 2.5, 0.5), del_level=(-2.25, 2.75, 0.5)
    ),
    'duad': variable(
        sname="duad", lname="d$\overline{u}$/d$t$ by residual adv.",
        fname="$\partial\overline{u}/\partial$$t$ by residual advection",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap="RdBu_r",
        level=(-2.0, 2.5, 0.5), del_level=(-2.25, 2.75, 0.5)),
    'duep': variable(
        sname="duep", lname="d$\overline{u}$/d$t$ by EP-flux div.",
        fname="$\partial\overline{u}/\partial$$t$ by EP-flux div.",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
        level=(-2.0, 2.5, 0.5), del_level=(-2.25, 2.75, 0.5)
    ),
    'dures': variable(
        sname="dures", lname="d$\overline{u}$/d$t$ residual",
        fname="$\partial\overline{u}/\partial$$t$ residual",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
        level=(-2.0, 2.5, 0.5), del_level=(-2.25, 2.75, 0.5)
    ),
    'ddt_ub': variable(
        sname="ddt_ub", lname="d$\overline{u}$/d$t$",
        fname="$\partial\overline{u}/\partial$$t$",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
        level=(-2.0, 2.5, 0.5), del_level=(-2.25, 2.75, 0.5)
    ),
    'dutem': variable(
        sname="dutem", lname="d$\overline{u}$/d$t$ by TEM diag.",
        fname="$\partial\overline{u}/\partial$$t by TEM diag.$",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
        level=(-2.0, 2.5, 0.5), del_level=(-2.25, 2.75, 0.5)
    ),
    'psi': variable(
        sname="psi", lname="Residual stream function",
        unit="$\mathrm{10^{6}\,kg\,s^{-1}}$", cmap="RdBu_r",
        level=(-100, 120, 20)
    ),
    'fu': variable(
        sname="fu", lname="EP flux", unit="$\mathrm{10^{4}\,kg\,s^{-2}}$",
        cmap=cmocean.cm.balance, level=(-400.0, 440.0, 80.0)
    ),
    'grad_ZONAL_MEAN_GWMF': variable(
        sname="dugw", lname=("d$\overline{u}$/d$t$ by GWMF z-div."),
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
        level=(-2.0, 2.5, 0.5), del_level=(-2.25, 2.75, 0.5)
    ),
    'grad_ZONAL_MEAN_GWMF_EN': variable(
        sname="dugw_e", lname=("d$\overline{u}$/d$t$ by eastward GWMF z-div."),
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
        level=(-2.0, 2.5, 0.5), del_level=(-2.25, 2.75, 0.5)
    ),
    'grad_ZONAL_MEAN_GWMF_WS': variable(
        sname="dugw_w", lname=("d$\overline{u}$/d$t$ by westward GWMF z-div."),
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
        level=(-2.0, 2.5, 0.5), del_level=(-2.25, 2.75, 0.5)
    ),
    'ddt_ua': variable(
        sname="ddt_ua", lname="d$\overline{u}$/d$t$",
        fname="$\partial\overline{u}/\partial$$t$",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
        level=(-2.0, 2.5, 0.5), del_level=(-2.25, 2.75, 0.5)
    ),
    'dures_ub': variable(
        sname="dures_ub", lname="d$\overline{u}$/d$t$ residual",
        fname="$\partial\overline{u}/\partial$$t$ residual",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
        level=(-2.0, 2.5, 0.5), del_level=(-2.25, 2.75, 0.5)
    ),
    'dures_ua': variable(
        sname="dures_ua", lname="d$\overline{u}$/d$t$ residual",
        fname="$\partial\overline{u}/\partial$$t$ residual",
        unit="$\mathrm{m\,s^{-1}\,day^{-1}}$", cmap=cmocean.cm.balance,
        level=(-2.0, 2.5, 0.5), del_level=(-2.25, 2.75, 0.5)
    )
}


diag_var = {
    'H0': variable(
        sname="H0", lname="height of $u=0\,\mathrm{m\,s^{-1}}$ line",
        unit="km", cmap=None, level=(0.0, 85.0, 5.0)
    )
}


# ==============================================================================
#                            E X P E R I M E N T S
# ==============================================================================
exp_att = {
    #
    #-------------------------- OLD DY-EXPERIMENTS -----------------------------
    #
    'dy11_02_p10d': experiment(
        name='dy11_02_p10d', exp_dir='experiments', label='dy11',
        group='dy_experiments', spd=24, color='green', ls='-', lw=0.8
    ),
    'dy12_02_p10d': experiment(
        name='dy12_02_p10d', exp_dir='experiments', label='dy12',
        group='dy_experiments', spd=24, color='green', ls='-', lw=0.8
    ),
    'dy13_02_p10d': experiment(
        name='dy13_02_p10d', exp_dir='experiments', label='dy13',
        group='dy_experiments', spd=24, color='green', ls='-', lw=0.8
    ),
    'dy14_02_p10d': experiment(
        name='dy14_02_p10d', exp_dir='experiments', label='dy14',
        group='dy_experiments', spd=24, color='green', ls='-', lw=0.8
    ),
    'dy16_02_p10d': experiment(
        name='dy16_02_p10d', exp_dir='experiments', label='dy16',
        group='dy_experiments', spd=24, color='green', ls='-', lw=1.0
    ),
    'dy17_02_p10d': experiment(
        name='dy17_02_p10d', exp_dir='experiments', label='dy17',
        group='dy_experiments', spd=24, color='brown', ls='-', lw=0.8
    ),
    'dy18_02_p10d': experiment(
        name='dy18_02_p10d', exp_dir='experiments', label='dy18',
        group='dy_experiments', spd=24, color='purple', ls='--', lw=0.8
    ),
    'dy19_02_p10d': experiment(
        name='dy19_02_p10d', exp_dir='experiments', label='dy19',
        group='dy_experiments', spd=24, color='black', ls='-', lw=0.8
    ),
    'dy20_02_p10d': experiment(
        name='dy20_02_p10d', exp_dir='experiments', label='dy20',
        group='dy_experiments', spd=24, color='black', ls='--', lw=1.0
    ),
    'dy21_02_p10d': experiment(
        name='dy21_02_p10d', exp_dir='experiments', label='dy21',
        group='dy_experiments', spd=12, color='black', ls='-', lw=1.5 #'#0466c8'
    ),
    'dy22_02_p10d': experiment(
        name='dy22_02_p10d', exp_dir='experiments', label='dy22',
        group='dy_experiments', spd=12, color='red', ls='--', lw=1.0
    ),
    'dy28_02_p10d': experiment(
        name='dy28_02_p10d', exp_dir='experiments', label='dy28',
        group='dy_experiments', spd=12, color='magenta', ls='--', lw=1.0
    ),
    'dy29_02_p10d': experiment(
        name='dy29_02_p10d', exp_dir='experiments', label='dy29',
        group='dy_experiments', spd=12, color='orange', ls='--', lw=1.0
    ),
    'dy33_02_p10d': experiment(
        name='dy33_02_p10d', exp_dir='experiments', label='dy33',
        group='dy_experiments', spd=12, color='red', ls='--', lw=1.0
    ),
    'dy36_02_p1m': experiment(
        name='dy36_02_p1m', exp_dir='experiments', label='dy36',
        group='dy_experiments', spd=12, color='red', ls='-', lw=1.0
    ),
    #
    #-------------------------- NEW DY-EXPERIMENTS -----------------------------
    #
    'dy37_02_p10d': experiment(
        name='dy37_02_p10d', exp_dir='experiments', label='dy37',
        group='dy_experiments', spd=12, color='black', ls='--', lw=1.0
    ),
    'dy39_02_p10d': experiment(
        name='dy39_02_p10d', exp_dir='experiments', label='dy39',
        group='dy_experiments', spd=12, color='red', ls='--', lw=1.0
    ),
    'dy40_02_p10d': experiment(
        name='dy40_02_p10d', exp_dir='experiments', label='dy40',
        group='dy_experiments', spd=12, color='blue', ls='--', lw=1.0
    ),
    'dy41_02_p10d': experiment(
        name='dy41_02_p0d', exp_dir='experiments', label='dy41',
        group='dy_experiments', spd=12, color='green', ls='--', lw=1.0
    ),
    #
    #---------------------------- CE-EXPERIMENTS -------------------------------
    #
    'ce1_r2b7_30s': experiment(
        name='ce1_r2b7_30s', exp_dir='experiments', label='ce1_r2b7_30s',
        group='ce_experiments', spd=6, color='red', ls='-', lw=1.0
    ),
    'ce2_r2b7_60s': experiment(
        name='ce2_r2b7_60s', exp_dir='experiments', label='ce2_r2b7_60s',
        group='ce_experiments', spd=6, color='red', ls='--', lw=1.0
    ),
    'ce3_r2b7_120s': experiment(
        name='ce3_r2b7_120s', exp_dir='experiments', label='ce3_r2b7_120s',
        group='ce_experiments', spd=6, color='red', ls=':', lw=1.0
    ),
    'ce4_r2b8_30s': experiment(
        name='ce4_r2b8_30s', exp_dir='experiments', label='ce4_r2b8_30s',
        group='ce_experiments', spd=6, color='orange', ls='--', lw=1.0
    ),
    'ce5_r2b8_60s': experiment(
        name='ce5_r2b8_60s', exp_dir='experiments', label='ce5_r2b8_60s',
        group='ce_experiments', spd=6, color='orange', ls='-', lw=1.0
    ),
    'ce6_r2b9_30s': experiment(
        name='ce6_r2b9_30s', exp_dir='experiments', label='ce6_r2b9_30s',
        group='ce_experiments', spd=6, color='black', ls='-', lw=1.0
    ),
    'ce7_r2b7_1km': experiment(
        name='ce7_r2b7_1km', exp_dir='experiments', label='ce7_r2b7_1km',
        group='ce_experiments', spd=6, color='green', ls='-', lw=1.0
    ),
    'ce8_r2b7_sma': experiment(
        name='ce8_r2b7_sma', exp_dir='experiments', label='ce8_r2b7_sma',
        group='ce_experiments', spd=6, color='purple', ls='--', lw=1.0
    ),
    #
    #---------------------- REANALYSIS & OBSERVATIONS --------------------------
    #
    'ERA5_1D': experiment(
        name='ERA5_1D', exp_dir='reanalysis', label='ERA5',
        group='ERA5_reanalysis', spd=12, color='#6b705c', ls='-', lw=1.5
    ),
    'ERA5_1h': experiment(
        name='ERA5_1h', exp_dir='reanalysis', label='ERA5',
        group='ERA5_reanalysis', spd=12, color='#6b705c', ls='-', lw=1.5
    ),
    'ERA5_2h': experiment(
        name='ERA5_2h', exp_dir='reanalysis', label='ERA5',
        group='ERA5_reanalysis', spd=12, color='#6b705c', ls='-', lw=1.5
    ),
    'ERA5_4h': experiment(
        name='ERA5_4h', exp_dir='reanalysis', label='ERA5',
        group='ERA5_reanalysis', spd=6, color='#6b705c', ls='-', lw=1.5
    ),
    'ERA5.1_2h': experiment(
        name='ERA5.1_2h', exp_dir='reanalysis', label='ERA5.1',
        group='ERA5_reanalysis', spd=12, color='mediumseagreen', ls=':', lw=1.2
    ),
    'ERA5.1_3h': experiment(
        name='ERA5.1_3h', exp_dir='reanalysis', label='ERA5.1',
        group='ERA5_reanalysis', spd=8, color='mediumseagreen', ls=':', lw=1.2
    ),
    'IMERG_2h': experiment(
        name='IMERG_2h', exp_dir='observations', label='IMERG',
        group='IMERG_observations', spd=12, color='navy', ls='-', lw=1.5
    ),
    'IMERG_3h': experiment(
        name='IMERG_sh', exp_dir='observations', label='IMERG',
        group='IMERG_observations', spd=8, color='navy', ls='-', lw=1.5
    ),
    'TRMM_3h': experiment(
        name='TRMM_3h', exp_dir='observations', label='TRMM',
        group='TRMM_observations', spd=8, color='navy', ls='--', lw=1.5
    ),
    #
    #--------------------------- PROD-EXPERIMENTS ------------------------------
    #
    'prod01_ref_west': experiment(
        name='prod01_ref_west', exp_dir='experiments',
        label='ref\u2013west', group='prod_experiments',
        spd=12, color='k', ls='-', lw=1.2, zorder=2
    ),
    'prod03_+2K_west': experiment(
        name='prod03_+2K_west', exp_dir='experiments', label='+2K\u2013west',
        group='prod_experiments', spd=12, color='#f8961e', ls='-', lw=1.2,
        zorder=4
    ),
    'prod04_+4K_west': experiment(
        name='prod04_+4K_west', exp_dir='experiments', label='+4K\u2013west',
        group='prod_experiments', spd=12, color='#F94144', ls='-', lw=1.2,
        zorder=5
    ),
    'prod05_ref_east': experiment(
        name='prod05_ref_east', exp_dir='experiments', label='ref\u2013east',
        group='prod_experiments', spd=12, color='k', ls='--', lw=1.2, zorder=3
    ),
    'prod08_+2K_east': experiment(
        name='prod08_+2K_east', exp_dir='experiments', label='+2K\u2013east',
        group='prod_experiments', spd=12, color='#f8961e', ls='--', lw=1.2,
        zorder=6
    ),
    'prod13_+4K_east': experiment(
        name='prod13_+4K_east', exp_dir='experiments', label='+4K\u2013east',
        group='prod_experiments', spd=12, color='#F94144', ls='--', lw=1.2,
        zorder=7
    ),
    'prod14_+2K_noCO2_west': experiment(
        name='prod14_+2K_noCO2_west', exp_dir='experiments',
        label='+2K\u2013noCO2\u2013west', group='prod_experiments', spd=12,
        color='lightseagreen', ls='-', lw=1.2, zorder=0
    ),
    'prod15_+2K_noSST_west': experiment(
        name='prod15_+2K_noSST_west', exp_dir='experiments',
        label='+2K\u2013noSST\u2013west', group='prod_experiments', spd=12,
        color='lightskyblue', ls='-', lw=1.2, zorder=1
    ),
    #
    #--------------------------- CLIM EXPERIMENTS ------------------------------
    #
    'clim01_ref_r2b9': experiment(
        name='clim01_ref_r2b9', exp_dir='experiments', label='clim01_ref_r2b9',
        group='clim_experiments', spd=8, color='black', ls='-', lw=1.2
    ),
    'clim02_ref_r2b8': experiment(
        name='clim02_ref_r2b8', exp_dir='experiments', label='clim02_ref_r2b8',
        group='clim_experiments', spd=8, color='black', ls='--', lw=1.2
    ),
    'clim03_nino_r2b8': experiment(
        name='clim03_nino_r2b8', exp_dir='experiments', label='clim03_nino_r2b8',
        group='clim_experiments', spd=8, color='#F94144', ls='--', lw=1.2
    ),
    'clim04_nina_r2b8': experiment(
        name='clim04_nina_r2b8', exp_dir='experiments', label='clim04_nina_r2b8',
        group='clim_experiments', spd=8, color='royalblue', ls='--', lw=1.2
    ),
    'clim05_ref_r2b8_lhdf': experiment(
        name='clim05_ref_r2b8_lhdf', exp_dir='experiments', label='clim05_ref_r2b8_lhdf',
        group='clim_experiments', spd=8, color='fuchsia', ls='--', lw=1.2
    ),
    'clim06_ref_r2b8_ndmp': experiment(
        name='clim06_ref_r2b8_ndmp', exp_dir='experiments', label='clim06_ref_r2b8_ndmp',
        group='clim_experiments', spd=8, color='olivedrab', ls='--', lw=1.2
    ),
    'clim07_ref_r2b8_snow': experiment(
        name='clim07_ref_r2b8_snow', exp_dir='experiments', label='clim07_ref_r2b8_snow',
        group='clim_experiments', spd=8, color='yellow', ls='-', lw=1.2
    ),
    'clim08_ref_r2b8_lvdf': experiment(
        name='clim08_ref_r2b8_lvdf', exp_dir='experiments', label='clim08_ref_r2b8_lvdf',
        group='clim_experiments', spd=8, color='purple', ls='-', lw=1.2
    ),
    'clim09_ref_r2b8': experiment(
        name='clim09_ref_r2b8', exp_dir='experiments', label='clim09_ref_r2b8',
        group='clim_experiments', spd=8, color='purple', ls='-', lw=1.2
    ),
    'clim10_ref_r2b8': experiment(
        name='clim10_ref_r2b8', exp_dir='experiments', label='clim10_ref_r2b8',
        group='clim_experiments', spd=8, color='purple', ls='-', lw=1.2
    ),
    'clim11_ref_r2b8': experiment(
        name='clim11_ref_r2b8', exp_dir='experiments', label='clim11_ref_r2b8',
        group='clim_experiments', spd=8, color='purple', ls='--', lw=1.2
    ),
    'clim12_ref_r2b8': experiment(
        name='clim12_ref_r2b8', exp_dir='experiments', label='clim12_ref_r2b8',
        group='clim_experiments', spd=8, color='purple', ls='-', lw=1.2
    ),
    'clim13_ref_r2b9': experiment(
        name='clim13_ref_r2b9', exp_dir='experiments', label='ICON',
        group='clim_experiments', spd=8, color='gray', ls='-', lw=1.2
    ),
    'clim13_ref_r2b9_review': experiment(
        name='clim13_ref_r2b9_review', exp_dir='experiments', label='ICON',
        group='clim_experiments', spd=8, color='gray', ls='-', lw=1.2
    ),
    'clim15_r2b8_temtest': experiment(
        name='clim15_r2b8_temtest', exp_dir='experiments', label='ICON',
        group='clim_experiments', spd=8, color='gray', ls='-', lw=1.2
    ),
    'clim16_r2b8_temtest': experiment(
        name='clim16_r2b8_temtest', exp_dir='experiments', label='ICON',
        group='clim_experiments', spd=8, color='gray', ls='-', lw=1.2
    ),
    #
    #---------------------------- QBC EXPERIMENTS ------------------------------
    #
    'qbc5002_r2b8l191_tran': experiment(
        name='qbc5002_r2b8l191_tran', exp_dir='experiments',
        label='qbc5002_r2b8l191_tran', group='qbc_experiments',
        spd=8, color='black', ls='-', lw=1.2
    ),
    'qbc5003_r2b8l191_tran': experiment(
        name='qbc5003_r2b8l191_tran', exp_dir='experiments',
        label='qbc5003_r2b8l191_tran', group='qbc_experiments',
        spd=8, color='black', ls='-', lw=1.2
    ),
    'qbc5004_r2b8l191_tran': experiment(
        name='qbc5004_r2b8l191_tran', exp_dir='experiments',
        label='qbc5004_r2b8l191_tran', group='qbc_experiments',
        spd=8, color='black', ls='-', lw=1.2
    ),
    'qbc5005_r2b7l191_tran': experiment(
        name='qbc5005_r2b7l191_tran', exp_dir='experiments',
        label='qbc5005_r2b7l191_tran', group='qbc_experiments',
        spd=8, color='black', ls='-', lw=1.2
    ),
    'qbc5010_r2b8l191_tran': experiment(
        name='qbc5010_r2b8l191_tran', exp_dir='experiments',
        label='qbc5010_r2b8l191_tran', group='qbc_experiments',
        spd=8, color='black', ls='-', lw=1.2
    ),
    'qbc5011_r2b7l291_tran': experiment(
        name='qbc5011_r2b7l291_tran', exp_dir='experiments',
        label='qbc5011_r2b7l291_tran', group='qbc_experiments',
        spd=8, color='black', ls='-', lw=1.2
    ),
    'qbc5012_r2b7l291_tran': experiment(
        name='qbc5012_r2b7l291_tran', exp_dir='experiments',
        label='qbc5012_r2b7l291_tran', group='qbc_experiments',
        spd=8, color='black', ls='-', lw=1.2
    ),
    'qbc5013_r2b8l291_tran': experiment(
        name='qbc5013_r2b8l291_tran', exp_dir='experiments',
        label='qbc5013_r2b8l291_tran', group='qbc_experiments',
        spd=8, color='black', ls='-', lw=1.2
    ),
}


# ==============================================================================
#                      S P E C T R A L   V A R I A B L E S
# ==============================================================================
class spc_pow_var:
    def __init__(self, sname, lname="FIXME", unit="FIXME", limit_1d=
                 [1e-11, 1e-9], level_2d=None):

        # -- basic properties
        self.sname = sname
        self.lname = lname
        self.unit = unit
        self.limit_1d = limit_1d
        self.level_2d = level_2d

        # -- derived properties
        self.label = f'power spectral density ({unit})'
        self.loglabel = f'power spectral density (log$_10$({unit}))'


spc_var = {
    'pr': spc_pow_var(
        sname="pr", lname="precipitation", unit="$\mathrm{mm^{2}\,day^{-2}}$",
        limit_1d=[1e-11, 1e-9], level_2d=np.arange(-3.6, -0.4, 0.2)
    ),
    'rlut': spc_pow_var(
        sname="rlut", lname="TOA outgoing longwave radiation",
        unit="$\mathrm{W^{2}\,m^{-4}}$", limit_1d=[1e-11, 1e-9],
        level_2d=np.arange(-3.6, -0.4, 0.2)
    ),
    'ua': spc_pow_var(
        sname="ua", lname="zonal wind", unit="$\mathrm{m^{2}\,s^{-2}}$",
        limit_1d=[1e-11, 1e-9], level_2d=np.arange(-2.0, 1.1, 0.2)
    ),
    'va': spc_pow_var(
        sname="va", lname="meridional wind", unit="$\mathrm{m^{2}\,s^{-2}}$",
        limit_1d=[1e-11, 1e-9], level_2d=np.arange(-2.0, 1.1, 0.2)
    ),
    'wa': spc_pow_var(
        sname="wa", lname="vertical wind", unit="$\mathrm{mm^{2}\,s^{-2}}$",
        limit_1d=[1e-11, 1e-9], level_2d=np.arange(-2.0, 1.1, 0.2)
    ),
    'ta': spc_pow_var(
        sname="ta", lname="temperature", unit="$\mathrm{K^{2}}$",
        limit_1d=[1e-11, 1e-9], level_2d=np.arange(-3.0, 0.1, 0.2)
    ),
    'EPFy': spc_pow_var(
        sname="fuy", lname="meridional EP flux", unit="$\mathrm{kg\,s^{-2}}$",
        limit_1d=[1e-11, 1e-9], level_2d=np.arange(-3.0, 0.1, 0.2)
    ),
    'EPFz': spc_pow_var(
        sname="fuz", lname="vertical EP flux", unit="$\mathrm{kg\,s^{-2}}$",
        limit_1d=[1e-11, 1e-9], level_2d=np.array(
            [-1.28, -0.64, -0.32, -0.16, -0.08, -0.04, -0.02, -0.01, 0.01, 0.02,
             0.04, 0.08, 0.16, 0.32, 0.64, 1.28])
    ),
    'ddt_ua_adv': spc_pow_var(
        sname="ddt_ua_adv", lname="d$\overline{u}$/d$t$ by adv.",
        unit="$\mathrm{m^{2}\,s^{-2}\,day^{-2}}$", limit_1d=[-1.8, 2.2, 0.4],
        level_2d=np.arange(-1.8, 2.2, 0.4)
    ),
    'ddt_ua_cor': spc_pow_var(
        sname="ddt_ua_cor", lname="d$\overline{u}$/d$t$ by cor.",
        unit="$\mathrm{m^{2}\,s^{-2}\,day^{-2}}$", limit_1d=[-1.8, 2.2, 0.4],
        level_2d=np.arange(-1.8, 2.2, 0.4)
    ),
    'ddt_ua_dmp': spc_pow_var(
        sname="ddt_ua_dmp", lname="d$\overline{u}$/d$t$ by dmp.",
        unit="$\mathrm{m^{2}\,s^{-2}\,day^{-2}}$", limit_1d=[-1.8, 2.2, 0.4],
        level_2d=np.arange(-1.8, 2.2, 0.4)
    ),
    'ddt_ua_hdf': spc_pow_var(
        sname="ddt_ua_hdf", lname="d$\overline{u}$/d$t$ by hdf.",
        unit="$\mathrm{m^s{2}\,s^{-2}\,day^{-2}}$", limit_1d=[-1.8, 2.2, 0.4],
        level_2d=np.arange(-1.8, 2.2, 0.4)
    ),
    'ddt_ua_pgr': spc_pow_var(
        sname="ddt_ua_pgr", lname="d$\overline{u}$/d$t$ by pgr.",
        unit="$\mathrm{m^{2}\,s^{-2}\,day^{-2}}$", limit_1d=[-1.8, 2.2, 0.4],
        level_2d=np.arange(-1.8, 2.2, 0.4)
    ),
    'tend_ua_vdf': spc_pow_var(
        sname="tend_ua_vdf", lname="d$\overline{u}$/d$t$ by vdf.",
        unit="$\mathrm{m^{2}\,s^{-2}\,day^{-2}}$", limit_1d=[-1.8, 2.2, 0.4],
        level_2d=np.arange(-1.8, 2.2, 0.4)
    ),
    'tend_ta_rlw': spc_pow_var(
        sname="tend_ta_rlw", lname="d$\overline{T}$/d$t$ by rlw.",
        unit="$\mathrm{K^{2}\,day^{-2}}$", limit_1d=[-1.8, 2.2, 0.4],
        level_2d=np.arange(-1.8, 2.2, 0.4)
    ),
}
