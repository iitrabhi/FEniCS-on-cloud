/**
  * Copyright 2023 Google LLC
  *
  * Licensed under the Apache License, Version 2.0 (the "License");
  * you may not use this file except in compliance with the License.
  * You may obtain a copy of the License at
  *
  *      http://www.apache.org/licenses/LICENSE-2.0
  *
  * Unless required by applicable law or agreed to in writing, software
  * distributed under the License is distributed on an "AS IS" BASIS,
  * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
  * See the License for the specific language governing permissions and
  * limitations under the License.
  */

module "node16" {
  source          = "./modules/embedded/modules/compute/vm-instance"
  deployment_name = var.deployment_name
  disk_size_gb    = 50
  instance_count  = 1
  instance_image = {
    family  = "ubuntu-2204-lts"
    project = "ubuntu-os-cloud"
  }
  labels       = var.labels
  machine_type = "n2-standard-96"
  metadata = {
    startup-script = "apt update\napt install -y wget python3-pip\n\n# Install fenics 2019\napt-get install -y software-properties-common\nadd-apt-repository -y ppa:fenics-packages/fenics\napt-get update\napt-get install -y fenics\n\nchown ubuntu:ubuntu /home/ubuntu/.bashrc"
  }
  network_self_link    = "default"
  project_id           = var.project_id
  region               = var.region
  subnetwork_self_link = "regions/us-central1/subnetworks/default"
  zone                 = var.zone
}
