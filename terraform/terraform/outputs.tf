output "vcn_name" {
  value = oci_core_vcn.main.display_name
}

output "vm_public_ip" {
  value = var.create_vm ? oci_core_instance.vm[0].public_ip : "VM not created"
}
