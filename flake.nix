{
	inputs = {
		nixpkgs.url = "nixpkgs";
	};

	# flake pour mon os - mehdi
	outputs = {nixpkgs, ...} : {
		devShells.x86_64-linux.default = let
			pkgs = import nixpkgs {system = "x86_64-linux";};
		in
		pkgs.mkShell {
			packages = with pkgs; [
				  (python3.withPackages (python-pkgs: [
						python-pkgs.ipython
						python-pkgs.numpy
						python-pkgs.tkinter
    			]))
			];
		};
	};
}
