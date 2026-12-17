.PHONY: srpm
srpm:
	@if [ -z "$(spec)" ]; then echo "ERROR: spec not set"; exit 1; fi
	dnf -y install rpmdevtools || true
	spectool -g -C "$$(dirname "$(spec)")" "$(spec)"
	rpmbuild -bs \
		--define "_sourcedir $$(dirname "$(spec)")" \
		--define "_specdir $$(dirname "$(spec)")" \
		--define "_srcrpmdir $(outdir)" \
		"$(spec)"
