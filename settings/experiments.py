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


# old DY-EXPERIMENTS -----------------------------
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
