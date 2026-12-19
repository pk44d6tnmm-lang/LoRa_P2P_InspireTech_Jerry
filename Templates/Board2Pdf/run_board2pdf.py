"""
Dossier PDF unique (fabrication ou assemblage) avec Board2Pdf, lance par le jobset KiCad
(job "Executer une commande").

KiCad execute la commande via cmd.exe et y abime les guillemets : la commande du jobset ne
contient donc ni guillemet ni espace. Les chemins sont lus dans l'environnement que KiCad
transmet (KIPRJMOD, KICAD10_3RD_PARTY) :

  C:/PROGRA~1/KiCad/10.0/bin/python.exe -c exec(open(__import__('os').environ['KIPRJMOD']+'/Templates/Board2Pdf/run_board2pdf.py',encoding='utf-8').read()) <Fabrication|Assembly> ${JOBSET_OUTPUT_WORK_PATH}/<fichier>.pdf

- charge la carte du projet, fixe DOC_TYPE (cartouche "... Fabrication Document") et recopie
  REVISION / RELEASE_DATE du projet dans le bloc titre (en memoire, rien n'est enregistre) ;
- trace les pages du .ini correspondant (Templates/Board2Pdf/fabrication.ini ou assemblage.ini) ;
- ecrit un seul PDF a l'emplacement demande.
Journal : Templates/Board2Pdf/derniere_generation_<type>.log
"""
import os
import sys
import glob
import traceback

INI = {'Fabrication': 'fabrication.ini', 'Assembly': 'assemblage.ini'}


def project_dir():
    p = os.environ.get('KIPRJMOD', '')
    if p and os.path.isdir(p):
        return p
    return os.getcwd()


def plugin_dir(prj):
    cands = []
    if os.environ.get('KICAD10_3RD_PARTY'):
        cands.append(os.path.join(os.environ['KICAD10_3RD_PARTY'], 'plugins', 'com_gitlab_dennevi_Board2Pdf'))
    # projets dans .../KiCad/10.0/projects/<pack>/<projet> -> .../KiCad/10.0/3rdparty
    cands.append(os.path.join(prj, '..', '..', '..', '3rdparty', 'plugins', 'com_gitlab_dennevi_Board2Pdf'))
    cands.append(os.path.join(os.path.expanduser('~'), 'Documents', 'KiCad', '10.0', '3rdparty', 'plugins',
                              'com_gitlab_dennevi_Board2Pdf'))
    for c in cands:
        c = os.path.abspath(c)
        if os.path.isfile(os.path.join(c, 'plot.py')):
            return c
    raise RuntimeError('Board2Pdf introuvable (installer Board2Pdf via le Gestionnaire de Plugins) : %s' % cands)


def run(doc_type, out_pdf):
    prj = project_dir()
    pcbs = [p for p in glob.glob(os.path.join(prj, '*.kicad_pcb'))]
    if len(pcbs) != 1:
        raise RuntimeError('carte introuvable ou ambigue dans %s : %s' % (prj, pcbs))
    pcb_path = pcbs[0]
    ini_path = os.path.join(prj, 'Templates', 'Board2Pdf', INI[doc_type])
    pdir = plugin_dir(prj)
    print('projet   : %s' % prj)
    print('carte    : %s' % pcb_path)
    print('config   : %s' % ini_path)
    print('plugin   : %s' % pdir)
    print('sortie   : %s' % out_pdf)
    sys.path.insert(0, pdir)

    import pcbnew
    import plot
    import persistence

    board = pcbnew.LoadBoard(pcb_path)
    rev, date = '', ''
    try:
        props = board.GetProperties()
        props['DOC_TYPE'] = doc_type
        try:
            props['KICAD_VERSION'] = 'KiCad E.D.A. ' + pcbnew.GetBuildVersion()
        except Exception:
            pass
        board.SetProperties(props)
        rev = str(props['REVISION']) if 'REVISION' in props else ''
        date = str(props['RELEASE_DATE']) if 'RELEASE_DATE' in props else ''
    except Exception as exc:
        print('Avertissement variables projet : %s' % exc)
    tb = board.GetTitleBlock()
    if rev:
        tb.SetRevision(rev)
    if date:
        tb.SetDate(date)
    tb.SetTitle('%s Document' % doc_type)
    board.SetTitleBlock(tb)

    cfg = persistence.Persistence(ini_path).load()
    out_pdf = os.path.abspath(out_pdf)
    os.makedirs(os.path.dirname(out_pdf), exist_ok=True)
    cfg['assembly_file_output'] = out_pdf
    ok = plot.plot_pdfs(board, **cfg)
    if ok and os.path.isfile(out_pdf) and os.path.getsize(out_pdf) > 0:
        print('PDF ecrit : %s (%d octets)' % (out_pdf, os.path.getsize(out_pdf)))
        return 0
    print('Echec de la generation : %s' % out_pdf)
    return 1


def main():
    args = [a for a in sys.argv[1:]]
    if len(args) != 2 or args[0] not in INI:
        print(__doc__)
        return 2
    doc_type, out_pdf = args
    logdir = os.path.join(project_dir(), 'Templates', 'Board2Pdf')
    log = os.path.join(logdir, 'derniere_generation_%s.log' % doc_type)
    old = sys.stdout
    code = 1
    with open(log, 'w', encoding='utf-8') as f:
        class Tee:
            def write(self, x):
                f.write(x)
                try:
                    old.write(x)
                except Exception:
                    pass

            def flush(self):
                f.flush()
        sys.stdout = sys.stderr = Tee()
        print('python   : %s' % sys.executable)
        try:
            code = run(doc_type, out_pdf)
        except Exception:
            traceback.print_exc()
            code = 1
        print('code de sortie : %s' % code)
    sys.stdout = old
    return code


if __name__ == '__main__':
    _code = main()
    try:
        sys.stdout.flush()
        sys.stderr.flush()
    except Exception:
        pass
    # Sortie immediate : evite le plantage de pcbnew/wx a la fermeture de
    # l'interpreteur (code retour non nul => KiCad croit que le job a echoue).
    os._exit(int(_code or 0))
