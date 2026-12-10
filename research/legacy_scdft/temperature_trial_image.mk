# Explicit2K/51column partial pilot; no old image driver is compiled.
include $(RESEARCH)/portable_gap/basis_compile.mk

temperature-trial-image.x: temperature_trial_image_driver.o temperature_trial_q.o block_linear_operator.o native_rotation.o slab_operator.o cached_kel.o cached_phonon.o tiled_operator.o tc_native_oracle.o native_coefficients.o streamed_coulomb.o saved_coulomb.o native_state_io.o hash_stream.o hash_pipe.o
	$(LD) $(LDFLAGS) -o $@ $^ $(CORELIBS)
temperature_trial_q.o: $(RESEARCH)/temperature_trial_q.f90
	$(MPIF90) $(FF) -fcheck=all -c $< -o $@
temperature_trial_image_driver.o: $(RESEARCH)/temperature_trial_image_driver.f90 temperature_trial_q.o block_linear_operator.o native_state_io.o saved_coulomb.o tc_native_oracle.o
	$(MPIF90) $(FF) -fcheck=all -c $< -o $@
