User Guide (v3)
===============

This guide covers v3 jobs, which run the ``transform_and_upload_v3`` pipeline
and write metadata with aind-data-schema v2. v2 jobs still work and are
described in the :doc:`UserGuide`.

What's different from v2
------------------------

- A job points at one folder, ``data_root``, instead of listing a source
  folder for each modality. The job's name and its S3 location come from the
  ``name`` in the ``data_description.json`` written by the ``gather_metadata``
  step.
- ``subject_id``, ``acq_datetime``, ``project_name`` and ``platform`` are no
  longer job fields. They're read from the metadata.
- The pipeline is a fixed list of steps. Every step can be changed or skipped.
- Besides job types, v3 has step presets: named settings for one step that
  can be reused across job types.

Concepts
--------

Steps
~~~~~

Each step runs as a job on the HPC, in this order:

-  ``create_staging_folder``: creates a temporary folder on VAST for the job.
-  ``gather_metadata``: writes the metadata files to the staging folder by
   running the aind-metadata-mapper GatherMetadataJob. The job's name and S3
   location come from the ``data_description.json`` it writes.
-  ``preprocessing``: optional work before the data is processed.
-  ``sanity_check``: checks the data before it's processed and uploaded.
-  ``processing``: runs once for each modality, for example to compress
   video or ephys data.
-  ``post_processing``: runs after every modality has been processed, for
   example to add the processing steps to the metadata.
-  ``upload``: uploads the data and metadata to S3.
-  ``post_upload``: registers the upload in DocDB and as a Code Ocean data
   asset.
-  ``trigger_pipelines``: runs once for each modality, starting Code Ocean
   pipelines on the new data asset.
-  ``cleanup``: removes the staging folder.

``processing`` and ``trigger_pipelines`` are fan-out steps. They list the
modalities to run for, and settings for one modality go under its
abbreviation. Both steps are required in a job, even if they're skipped.

Each step accepts the same fields as a v2 Task (``skip_task``, ``image``,
``image_version``, ``image_resources``, ``job_settings`` and
``command_script``), plus ``step_preset``.

Job types and step presets
~~~~~~~~~~~~~~~~~~~~~~~~~~

Most jobs only need a ``job_type``. A job type stores the settings for each
step in AWS Parameter Store, so a request only sets what's different.

-  For each step, the pipeline uses the job type's preset for that step, or
   the ``default`` job type's if the job type doesn't have one. For fan-out
   steps, the preset for the modality is used, or the ``default`` modality's.
-  A step preset is a named set of settings for one step, like
   ``video_compression`` for ``processing``. Setting ``step_preset`` on a step
   uses that step preset instead of the job type's preset. A job type's preset
   can also point at a step preset.
-  Settings in the request are merged on top of the preset, so only the
   fields that are set are changed.
-  Use the ``custom`` job type to skip job type presets and set every step
   yourself.

Job types and step presets are listed on the ``Job Parameters`` page when
``v3`` is selected. Please reach out to Scientific Computing for help with
defining a job type or step preset.

Prerequisites
-------------

-  The data for a job should be in one folder on a shared network drive such
   as VAST, organized by modality. See
   `aind-file-standards <https://allenneuraldynamics.github.io/aind-file-standards>`__
   for more information.
-  Only one job can be queued or running for a ``data_root`` at a time.

Using the web portal
--------------------

Access to the web portal is available only through the VPN. The web portal can
be accessed at `http://aind-data-transfer-service/ <http://aind-data-transfer-service>`__

-  Click the ``Job Submit Template`` link and download the v3 template.
-  Create one row per job. Files with a ``data_root`` column are read as v3
   jobs, and other files as v2 jobs, so a file can't mix the two.
-  Columns:

   -  job_type (required): a v3 job type, or ``custom``.
   -  data_root (required): the folder with the data to upload.
   -  modalities: a semicolon-separated list of modality abbreviations, for
      example ``behavior;behavior-videos``. It sets the modalities for
      ``processing``, ``trigger_pipelines`` and the ``gather_metadata`` data
      description.
   -  s3_bucket: ``default``, ``private`` or ``open``. Defaults to
      ``default``.
   -  user_email: an email address for this job's notifications, if it should
      differ from the one entered on the page.
   -  Step settings, with the path separated by periods, for example
      ``upload.skip_task``, ``gather_metadata.step_preset`` or
      ``processing.behavior-videos.step_preset``. A
      ``<step>.modalities`` column, like ``trigger_pipelines.modalities``,
      sets that step's modalities instead of the ``modalities`` column.

-  Attach the file on the ``Submit Jobs`` page. The jobs are checked and shown
   in a table before you click ``Submit``.

See `example.csv <https://github.com/AllenNeuralDynamics/aind-data-transfer-service/tree/main/docs/examples/v3/example.csv>`__
for an example file.

Using the REST API and Python clients
-------------------------------------

v3 jobs can be checked and submitted at:

-  ``http://aind-data-transfer-service/api/v3/validate_json``
-  ``http://aind-data-transfer-service/api/v3/submit_jobs``

Each request can have up to 50 jobs. ``user_email`` and
``email_notification_types`` set at the top of the request are used for jobs
that don't set their own.

We recommend using the Python client, which checks requests before sending
them:

.. code:: bash

   pip install aind-data-transfer-service-client

.. code:: python

   from aind_data_transfer_service_client import (
       ApiClient,
       Configuration,
       DefaultApi,
       SubmitJobRequestV3,
   )

   request = SubmitJobRequestV3.from_dict(
       {
           "user_email": "user@example.com",
           "upload_jobs": [
               {
                   "job_type": "ecephys",
                   "data_root": "/allen/aind/scratch/working_group/ecephys_655019_2023-04-03",
                   "tasks": {
                       "processing": {"modalities": ["ecephys"]},
                       "trigger_pipelines": {"modalities": ["ecephys"]},
                   },
               }
           ],
       }
   )
   with ApiClient(Configuration()) as api_client:
       print(DefaultApi(api_client).submit_jobs_v3(request))

-  The client uses the production server. For the dev server, use
   ``Configuration(server_index=1)``, or set ``host`` to another url.
-  An ``ApiException`` with the errors is raised if the request is invalid.
-  ``aind-data-transfer-service-async-client`` has the same API for asyncio.

For more examples, see the scripts in
`examples/v3 <https://github.com/AllenNeuralDynamics/aind-data-transfer-service/tree/main/docs/examples/v3>`__.

Viewing the status of submitted jobs
------------------------------------

v3 jobs are listed on the ``Job Status`` page with v2 jobs. Filter by the
``transform_and_upload_v3`` Dag ID to see only v3 jobs. A v3 job's name is its
``data_root`` folder name. Jobs can be canceled from this page.

Managing job types and step presets
-----------------------------------

On the ``Job Parameters`` page, select ``v3`` to see the v3 job types and the
step presets. Signed-in users can add and edit them there. Changes made on
this page are used right away. Changes made directly in AWS Parameter Store can
take up to a minute to be used.
