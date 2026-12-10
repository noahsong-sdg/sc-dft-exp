# Independent2K full-sum oracle; historical8.05K driver is never compiled here.
include $(RESEARCH)/portable_gap/z_sweep.mk

temperature-z-oracle.x: temperature_z_oracle_driver.o temperature_z_oracle_control.o native_oracle_z.o z_checkpoint.o native_rotation.o slab_operator.o native_state_io.o native_coefficients.o hash_stream.o hash_pipe.o
	$(LD) $(LDFLAGS) -o $@ $^ $(CORELIBS)
temperature_z_oracle_control.o: $(RESEARCH)/temperature_z_oracle_control.f90
	$(MPIF90) $(FF) -fcheck=all -c $< -o $@
native_oracle_z.o: $(RESEARCH)/portable_gap/native_oracle_z.f90 slab_operator.o
	$(MPIF90) $(FF) -fcheck=all -c $< -o $@
temperature_z_oracle_driver.o: $(RESEARCH)/temperature_z_oracle_driver.f90 temperature_z_oracle_control.o native_oracle_z.o z_checkpoint.o native_state_io.o native_coefficients.o
	$(MPIF90) $(FF) -fcheck=all -c $< -o $@
