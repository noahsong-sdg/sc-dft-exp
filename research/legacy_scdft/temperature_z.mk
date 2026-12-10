# Fresh custom-source build; pinned public QE libraries/modules are dependencies.
include $(RESEARCH)/portable_gap/z_sweep.mk

temperature-z.x: temperature_z_driver.o temperature_z_control.o z_checkpoint.o prefix_operator.o zsf_workspace.o native_rotation.o slab_operator.o native_state_io.o native_coefficients.o hash_stream.o hash_pipe.o
	$(LD) $(LDFLAGS) -o $@ $^ $(CORELIBS)
temperature_z_control.o: $(RESEARCH)/temperature_z_control.f90
	$(MPIF90) $(FF) -fcheck=all -c $< -o $@
temperature_z_driver.o: $(RESEARCH)/temperature_z_driver.f90 temperature_z_control.o z_checkpoint.o prefix_operator.o native_state_io.o native_coefficients.o
	$(MPIF90) $(FF) -fcheck=all -c $< -o $@
