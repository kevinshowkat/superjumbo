with import <nixpkgs> {};
let
  python = python37;
  pythonPackages = python.pkgs;
in mkShell rec {
    name = "pip-env";
    buildInputs = with pythonPackages; [
        # System requirements.
        readline
        git
        postgresql
        python

        # Python requirements (enough to get a virtualenv going).
        h5py
        jupyter
        requests
        tensorflow
        typed-ast
        pandas
        virtualenvwrapper

        libffi
        openssl
    ];
  shellHook = ''
    # Allow the use of wheels.
    SOURCE_DATE_EPOCH=$(date +%s)

    # Augment the dynamic linker path or other packages you care about
    export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:${pkgs.ncurses}/lib

    VENV=master37env
    if test ! -d $VENV; then
      virtualenv $VENV
    fi
    source ./$VENV/bin/activate

    # allow for the environment to pick up packages installed with virtualenv
    export PYTHONPATH=`pwd`/$VENV/${python.sitePackages}/:$PYTHONPATH

    export REDIS_URL=redis://

    alias test="python manage.py test"
    alias serve="python manage.py runserver"

    pip install -r requirements.txt
    python manage.py migrate
  '';
}
