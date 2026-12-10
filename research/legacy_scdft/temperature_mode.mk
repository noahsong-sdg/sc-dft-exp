# Complete fresh2K images only; no image production or old Ritz checkpoint.
include $(RESEARCH)/temperature_image.mk

temperature-mode.x: temperature_mode_driver.o temperature_trial_q.o linear_image_checkpoint.o tc_subspace.o native_rotation.o slab_operator.o cached_kel.o cached_phonon.o native_coefficients.o streamed_coulomb.o saved_coulomb.o native_state_io.o hash_stream.o hash_pipe.o
	$(LD) $(LDFLAGS) -o $@ $^ $(CORELIBS)
temperature_mode_driver.o: $(RESEARCH)/temperature_mode_driver.f90 temperature_trial_q.o linear_image_checkpoint.o tc_subspace.o native_state_io.o saved_coulomb.o
	$(MPIF90) $(FF) -fcheck=all -c $< -o $@
